#!/usr/bin/env python3
"""Generate PARTS.jsonl: one terse line per SuperInstance part.

Source of truth for a minimal/greenhorn agent: published crates owned by
SuperInstance on crates.io, plus a small explicit list of GitHub-only parts
that resolve known duplicate pairs before they are published.
Canonical copy lives in SuperInstance/superinstance (flagship entry point);
SuperInstance/synergy-brainstorming carries an identical mirror + notes.
Generate once, copy identical files to both. Stdlib only.

Schema per line (~40 tokens):
  id, role, in, out, alloc, status(canonical|experimental|deprecated),
  replaces (for non-canonical: the id to use instead; null if canonical),
  when_NOT_to_use, ready_for_agent (true only if maturity_stamp.py executed
  forbid-unsafe + zero-dep + doctest checks and all passed; false = unstamped
  or failed, see maturity.json), optional repo (only if not SuperInstance/<id>),
  optional src:"github" (unpublished; absence means crates.io).

Inference is conservative: placeholder/thin descriptions yield "unknown"
fields and experimental status, never invented interfaces.
"""
import argparse, collections, itertools, json, math, os, re, subprocess, sys, time
import urllib.request

OWNER_LOGIN = "SuperInstance"
# GitHub-only parts included so duplicate resolution is explicit pre-publish.
# Recipe bricks (RECIPES/ 01-15) are included even before they publish:
# greenhorn test 2026-12-27 failed because 14/24 bricks were absent here.
EXTRA_REPOS = ["spectral-gap-cert", "certified-spectral-gap", "e-process", "anytime-valid",
    "agent-perception", "deadband-primitive", "entropy-estimators", "escrow-budget",
    "escrow-crdt", "evolving-state-ledger", "gaussian-eisenstein", "harmonic-entropy",
    "invariant-flow", "obstruction-consensus", "proof-carrying-decision",
    "sensor-geometry", "seqe-guard", "splat-lattice", "bayesopt-core",
    "constraint-diffusion"]  # + contract-20 bricks (catalog-land 2026-12-27)
# Manual duplicate resolutions, evidence-inspected 2026-12-27 (see PARTS-README):
# loser -> (winner, status). spectral-gap (published) remains canonical for
# estimation; spectral-gap-cert is the canonical certifier among the cert pair
# (tests/known_spectra.rs, CHANGELOG, docs/SYNERGY.md, exact Cheeger) but is
# unpublished, hence experimental. e-process (multi-module, invariant/
# simulation/readme tests, proving-ground example) beats anytime-valid
# (single-file) despite the latter's forbid(unsafe_code).
MANUAL = {
    "certified-spectral-gap": ("spectral-gap-cert", "deprecated"),
    "anytime-valid": ("e-process", "deprecated"),
    "spectral-gap-cert": (None, "experimental"),
    "e-process": (None, "canonical"),
    "spectral-gap": (None, "canonical"),  # published estimator; cert pair is separate role
    # flux-vm-core is the profiled constraint VM (recipe 12, verified);
    # flux-vm-v3 is a different stack VM, not its successor. Cluster
    # similarity wrongly deprecated it (audit 2026-12-27).
    "flux-vm-core": (None, "canonical"),
}
# Cargo.toml descriptions inspected 2026-12-27; fallback if gh is unavailable.
EXTRA_DESC = {
    "spectral-gap-cert": "Certified spectral gap and Cheeger bounds: exact conductance, residual enclosures, checkable certificates",
    "certified-spectral-gap": "Certified spectral gaps: residual eigenvalue enclosures and Cheeger bounds as checkable certificates",
    "e-process": "Anytime-valid inference: e-values, betting e-processes, confidence sequences for bounded means",
    "anytime-valid": "Anytime-valid inference: e-values, e-processes and confidence sequences with Ville guarantees",
    # Cargo.toml descriptions inspected 2026-12-27 (recipe bricks).
    "agent-perception": "Snap-timed perception scheduling for agents: perception budgets, deadbands, tells, and staleness bounds so when you check is a decision, not a habit",
    "deadband-primitive": "Deadband/hysteresis filter as a provable primitive: a no-chatter bound on event count from total variation",
    "entropy-estimators": "Bias-corrected entropy, Renyi/min-entropy and mutual-information estimators with error bars and honest refusal",
    "escrow-budget": "Fault-tolerant budget conservation for distributed multi-agent delegation: exclusive quantized escrow credits, pre-dispatch reservation, quarantine of uncertain effects, and six machine-checked invariants.",
    "escrow-crdt": "Invariant-preserving escrow CRDT: replicas spend from a shared budget under partition and merge without ever overdrawing it",
    "evolving-state-ledger": "Constraint-native evolving state: budget law gamma+H=C, floor, deadband-with-carry writes, snap-timed checks, dirty-cell tracking for incremental (quilt-style) recompute",
    "gaussian-eisenstein": "Exact Gaussian and Eisenstein integer arithmetic with UFD prime factorization and norm certificates",
    "harmonic-entropy": "Harmonic-number entropy estimator for discrete distributions with infinite support (Mesner 2025), with plug-in, Miller-Madow and Chao-Shen comparators. Zero dependencies.",
    "invariant-flow": "Constraint-native continuous-time dynamics: budget-conserving vector fields (tangent projection, skew generators, simplex flow), invariant-preserving integrators (Cayley/midpoint, implicit midpoint, projected RK4), deadband gating and snap-timed stepping",
    "obstruction-consensus": "Agreement as a measurement: disagreement as cohomology obstruction (Hodge gradient/cycle split, cycle holonomy, spectral convergence certificate). Transport-agnostic, zero dependencies.",
    "proof-carrying-decision": "Advisor-only constraint-native decisions: budget allocation feasible by construction, deadband snap timing, honest uncertainty bounds, and proof-carrying decision certificates a checker can verify in O(n)",
    "sensor-geometry": "Exact rational orientation, snap sampling, deadband filtering and lattice quantization for sensor drivers",
    "seqe-guard": "SeqE-Guard: online closed testing with sequential e-values - simultaneous true-discovery lower bounds for arbitrary queried subsets (Fischer & Ramdas, arXiv:2407.15733)",
    "bayesopt-core": "Bayesian optimization core: GP surrogate, acquisition functions, hard-constraint candidate filtering, deterministic experiment ledger",
    "constraint-diffusion": "Constraint-native diffusion sampling: exact projection onto the floored budget simplex, tangent-space noise, armed deadband stopping, and refusal-by-construction for infeasible frames",
    "splat-lattice": "Eisenstein A2 lattice quantization, conservation-budget pruning, origin-relative codec, snap trigger and error-weighted event scheduling for Gaussian splatting",
}
# Real when_NOT_to_use sentences (greenhorn test 2026-12-27 fix).
# Keys: top-60 canonical by downloads (2026-12-27 cache) + every RECIPES
# brick + neighbours a greenhorn wrongly picks for stiff-ODE/autograd.
WHEN_NOT = {
 # --- recipe bricks (all 15 recipes) ---
 "agent-perception": "Not a sensor or perception model: it only schedules when to look (deadband/tell/staleness/budget). Do not use if looking is free, or if a missed check is catastrophic and unbounded checking is correct.",
 "bearing-uncertainty": "Not a point estimator and not Bayesian inference: bearing-only geometry that refuses when the position is unobservable. Do not use if a point estimate is required even when geometry cannot support it.",
 "certified-spectral-gap": "Deprecated duplicate: do not pick this even if the task says 'certified spectral gap' by name. Use spectral-gap-cert for the certificate, spectral-gap for the estimate.",
 "conservation-core": "Not for a quantity that legitimately grows or shrinks undeclared, and not an ODE integrator: declare creation/destruction as explicit spend, or the audit correctly reports drift.",
 "deadband-filter": "Not the proved event-count bound with receipt (that is deadband-primitive): this is exact-boundary report-on-exception/hysteresis semantics for telemetry, no_std. Do not use if you need the total-variation theorem.",
 "deadband-primitive": "Not a control loop, plant model, or drift hypothesis test: it only gates emit-on-move and bounds event count by total variation. A signal with infinite total variation gets a vacuous bound.",
 "e-process": "Not for a single fixed-horizon test with no peeking (a z-test is more powerful), and not for unbounded or heavy-tailed data: observations must be in [0,1] (rescale first). It does no ODE integration and no autograd/training.",
 "entropy-codec": "Not for already-compressed or encrypted bytes (entropy near 8 bits/byte, nothing to win), and not a zstd/standard-format interop codec.",
 "entropy-estimators": "Not for streaming data whose distribution drifts (the estimate goes stale) and not for tiny samples it refuses: bias-corrected estimates with error bars need enough observations.",
 "escrow-budget": "Not for one process/one writer with no retries or partitions (a plain counter is cheaper), and not Byzantine-proof: untrusted agents still need signatures.",
 "escrow-crdt": "Not a general-purpose CRDT (text, counters, sets) and not Byzantine agreement: replicas only spend from one shared budget under partition and merge without overdrawing it.",
 "evolving-state-ledger": "Not a general database or event log: state must obey the gamma+H=C budget law with floor and deadband-with-carry writes, or the ledger correctly refuses.",
 "flux-vm-core": "Not native execution and no host syscalls/network/GPU inside the job (effects belong to the host). It is the profiled constraint VM, not a deprecated duplicate of flux-vm-v3.",
 "fuel-meter": "Not a wall-clock timeout or OS resource limit: deterministic charge-before-work fuel accounting only, so it cannot stop code that never charges fuel.",
 "gaussian-eisenstein": "Not float complex arithmetic and not arbitrary algebraic integers: exact Gaussian/Eisenstein integer arithmetic and UFD factorization only.",
 "harmonic-entropy": "Not needed for a small finite alphabet where plug-in/Miller-Madow already suffice, and not for streaming distributions: it estimates entropy over infinite alphabets from a sample.",
 "invariant-flow": "Not stiff or accuracy-first ODE integration and not reverse-mode autograd/training: invariant-preserving steps keep the budget law, but invariant does not mean accurate. No stiff solver (BDF/Radau) and no gradients exist here.",
 "obstruction-consensus": "Not a Byzantine agreement protocol and not transport/gossip itself: it only measures whether disagreement is a real cycle obstruction. If disagreement is noise or lag, gossip will converge without it.",
 "plato-tile-core": "Not for free-form documents with no identity/versioning, and not semantic embedding dedup: dedup is exact/Jaccard over tiles.",
 "proof-carrying-decision": "Advisor only, never a gate: do not use it to enforce, actuate, or authorize anything. It proposes a feasible allocation with a checkable certificate; a human or another system decides.",
 "sensor-geometry": "Not float sensor fusion or Kalman filtering: exact rational orientation, snap sampling and lattice quantization. Do not use if you need arbitrary float angles at sensor rate or full SO(3) quaternions.",
 "seqe-guard": "Not a single-hypothesis fixed-horizon test: online closed testing for many hypotheses/subsets with sequential e-values. For one stream use e-process.",
 "spectral-gap": "Not for directed, signed, or time-varying graphs, and not an exact small-graph certificate (that is spectral-gap-cert). On large graphs with a tiny gap the interval may be crude: trust [lower, upper], not theta.",
 "spectral-gap-cert": "Not for large graphs: exact Cheeger enumeration refuses n > 24 rather than approximating. Not directed graphs or isolated vertices, and not a rough estimate (that is spectral-gap).",
 "splat-lattice": "Not when quality is judged perceptually with no hard budget, or when splats carry view-dependent terms that mass ignores: it prunes/quantizes under a conservation budget.",
 "anytime-valid": "Deprecated duplicate: do not pick this for anytime-valid inference. Use e-process.",
 "bayesopt-core": "Not high-dimensional or distributed tuning (use Optuna/BoTorch): small dense GP core with hard-constraint candidate filtering only.",
 "constraint-diffusion": "Not image/text diffusion models (use an ML framework): it samples constrained allocations on the floored budget simplex and refuses infeasible frames.",
 # --- stiff/autograd neighbours (greenhorn task 3) ---
 "numerics-ode": "Explicit solvers only (Euler, RK4, Adams-Bashforth, Dormand-Prince RK45): not stiff systems, which need implicit BDF/Radau, and no autograd or parameter training.",
 "constraint-dynamics": "Not an ODE/PDE solver and not autograd: constraint propagation, collision and emergent structure in agent systems, with no stiff integration or gradients.",
 "lau-control-theory-agents": "Not a stiff ODE solver and not autograd/training: classical/modern control analysis (stability, controllability, observability, optimal control) for agents.",
 "constraint-hamiltonian": "Not stiff dissipative ODE integration and not autograd: Hamiltonian systems with holonomic constraints and symplectic integration only.",
 "finite-difference-pde": "Not stiff ODE integration and not autograd: finite-difference heat/wave/Poisson/advection-diffusion PDE grids only.",
 # --- top-60 canonical by downloads ---
 "spectral-prosody": "Not general graph mixing or eigenvalue estimation (use spectral-gap): Laplacian spectra of speech prosody and verse metre only.",
 "constraint-theory-core": "Not continuous optimization or arbitrary float angles: it snaps vectors to exact Pythagorean directions, so quantization to those directions is by design.",
 "quilt-cell": "Not a standalone math or statistics library: the reactive typed cellular runtime substrate; do not pull it in for one formula.",
 "convex-hull-rs": "Not 3D hulls, concave hulls, or alpha shapes: 2D convex hull algorithms (Graham/Jarvis/Quickhull/Chan) only.",
 "fluxvm": "Not native/host execution with syscalls: a zero-dependency FLUX bytecode register VM with assembler/disassembler.",
 "eisenstein": "Not float geometry or arbitrary lattices: exact hexagonal-lattice constraints via Eisenstein integers only.",
 "holonomy-consensus": "Explicitly not a BFT protocol: a zero-holonomy consistency check over cycles of agent transforms; it reaches no agreement by itself.",
 "flux-isa": "Not a general CPU ISA and not for executing arbitrary programs: FLUX stack-based constraint bytecode encoding/compilation.",
 "constraint-theory-llvm": "Not portable or no_std: CDCL to LLVM IR to AVX-512 with direct x86-64 emission; do not use off x86-64/AVX-512.",
 "observation-primitive": "Not storage, transport, or analysis: the observation substrate atom only; everything downstream is another part.",
 "conservation-checker": "Not exact-equality auditing: one-sided must-not-decrease quantities only. For declare-and-audit drift use conservation-core.",
 "pythagorean48-codes": "Not general error-correcting codes and not cryptography: shared 48-direction trust encoding for fleet agents.",
 "lau-category-theory": "Not full category theory: finite categories as lookup tables; limits, Yoneda and named monads are formal placeholders.",
 "flux-lucid": "Not a small single-purpose dependency: the unified constraint ecosystem (CDCL, LLVM, AVX-512, GL(9) consensus); pick the narrow crate if you need one piece.",
 "phi-address": "Not cryptographic content addressing or an integrity proof: Penrose aperiodic cell addresses from the golden-ratio conjugate.",
 "ab-testing": "Not sequential peeking (use e-process) and not Bayesian testing: fixed-horizon chi-squared and Welch t-test only.",
 "plato-dcs": "Not a general task scheduler or orchestrator: the Divide-Conquer-Synthesize execution protocol only.",
 "spectral-conservation": "Not a plain lambda2 estimate (use spectral-gap): tracks I = spectral gap plus participation entropy of a symmetric coupling matrix along a trajectory.",
 "constraint-crdt": "Not general CRDT data types (text/counters/sets): CRDT-backed constraint states for distributed fleet consensus.",
 "constraint-theory-metrics": "Not runtime snapping or enforcement: benchmarking and analysis of constraint theory only.",
 "constraint-theory-nn": "Not general ML nearest neighbours or high-dimensional ANN: exact 1-NN on the Pythagorean manifold only.",
 "plato-deploy-policy": "Not a deployment executor: it only routes changes through Live/Monitored/Human-Gated tiers by belief score.",
 "construct-core": "Not a turnkey agent: layered trait runtime for the SuperInstance Construct API; you supply the behaviour.",
 "quilt-zin": "Not standalone input validation: the Quilt cell Z_in input-space primitive, meant to compose inside quilt-cell.",
 "phi-lattice": "Not ordinary periodic lattices or general PDE solving: Penrose P3 quasilattice fields/operators with exact Z[phi] arithmetic.",
 "ternary-consensus": "Not BFT or production consensus: an in-process teaching simulation of ternary voting and plurality leader election.",
 "guard2mask": "Not runtime safety enforcement: compiles the GUARD DSL to a GDSII silicon mask.",
 "quilt-topology": "Not general graph analytics: the Quilt Graph substrate-topology primitive with beta-1 computation.",
 "quilt-murmur": "Not reliable messaging or transport: the Quilt gossip primitive; delivery guarantees are not its contract.",
 "cathedral-probe": "Not runtime monitoring or tracing: spectral topology analysis of a microservice/component graph snapshot.",
 "quilt-jepa": "Not a pretrained JEPA model or inference engine: the Quilt JEPA cell primitive scaffold.",
 "sheaf-cohomology": "Not plain graph lambda2 (use spectral-gap): cellular sheaves, Betti numbers and sheaf Laplacians on graphs/complexes.",
 "quilt-save": "Not general serialization: the .qzt Quilt cell save/load format only.",
 "quilt-zout": "Not standalone output or rendering: the Quilt cell Z_out output-space primitive.",
 "cargo-line-tycoon-substrate": "Not a general game engine: the polyformal Quilt substrate for cargo-line-tycoon specifically.",
 "constraint-theory-demo": "Not a production dependency: a self-contained demo of snap/holonomy/angular-NN on Pythagorean manifolds.",
 "ternary-types": "Not floating-point ML tensors: balanced ternary Trit/TritVector/TernaryMatrix with Z3 arithmetic.",
 "crackle-runtime": "Not a deterministic workflow runtime: detects clustering/correlation/phase-transition patterns across task outputs.",
 "holodeck-rust": "Not lightweight or headless math: a GPU-accelerated simulation environment for the Cocapn fleet.",
 "arithmetic-code": "Not a standard compression format or zstd interop: arithmetic coding where the decoder needs the same trainable frequency model.",
 "negative-space-testing": "Not a replacement unit-test framework: it defines what code does NOT do; ordinary assertions still belong in ordinary tests.",
 "compress-huffman-rs": "Not adaptive/streaming compression or arithmetic coding: static Huffman where the code table must be shared with the decoder.",
 "ecc-codes": "Not cryptography or authenticated encryption: Hamming/Reed-Solomon/convolutional/CRC error correction gives no secrecy or adversarial integrity.",
 "token-stream": "Not a lexer or parser for any language: token-stream position/lookahead/span plumbing for compiler infrastructure.",
 "difftop-rs": "Not numerical geometry or mesh processing: differential topology (manifolds, tangent bundles, differential forms, Stokes).",
 "ternary-lattice": "Not cryptography: Z3 {-1,0,+1} linear algebra with a noiseless LWE-shaped teaching sample.",
 "penrose-memory": "Not a general key-value store or database: an aperiodic memory palace with tile lifecycle and Lamport clocks.",
 "rigid-body": "Not a full physics engine: one 2D rigid box falling and bouncing on a floor with impulse contacts.",
 "lau-shell-transport": "Not network RPC: inter-shell message passing via files, stdio and memory only.",
 "ratatui-guardian": "Not a TUI framework: frame-budget tracking and waste detection for ratatui apps.",
 "cuda-energy": "Not GPU power management: ATP budgets, circadian rhythm, apoptosis and epigenetic memory as a model.",
 "entropy-conservation": "Not an entropy estimator or codec: a mathematical framework for conservation of verification entropy.",
 "cmidi-conservation": "Not budget enforcement: budget monitoring rendered as harmonic tension in MIDI; it reports, it does not block.",
 "cmidi-core": "Not a music sequencer or MIDI driver: conversational MIDI protocol encoding multi-agent discourse as symbolic music.",
 "lau-room-native": "Not a chat-room server: a room-native agent system where the room is the agent context.",
 "tda-rs": "Not general graph analytics: topological data analysis (persistent homology, simplicial complexes, Mapper, Betti curves).",
 "flux-tensor-midi": "Not a MIDI library: PLATO rooms as musicians with T-0 clocks and Eisenstein rhythmic snap.",
 "conservation-verify": "Not the conservation ledger itself (use conservation-core): tools to verify/test conservation laws in ternary agent systems.",
 "cuda-assembler": "Not a general assembler or CUDA toolchain: text-to-bytecode for agent instruction sets with confidence opcodes.",
 "graph-coloring-rs": "Not optimal coloring for hard large graphs: greedy/backtracking/DSATUR/Welsh-Powell with chromatic bounds, pure Rust.",
 # --- next canonical by downloads (lane B 2026-12-27): real when_NOT ---
 "optimization-algorithms": "Not constrained or convex-certified optimization (use convex-rs) and not GP Bayesian tuning (bayesopt-core): SGD/Adam/L-BFGS/Nelder-Mead/annealing/PSO unconstrained minimizers only.",
 "ternary-cell": "Not a runtime, store, or scheduler: a 3-byte stack ternary cell value type; composition, persistence and ticking belong to quilt-cell/ternary-types.",
 "witness-topology": "Not full persistent homology on all pairs (tda-rs): nearest-k landmark/witness complexes, so Betti numbers are landmark-relative approximations.",
 "ternary-hash": "Not cryptographic hashing or integrity proof: fingerprinting ternary data only; use a real hash (blake3/sha2) against adversaries.",
 "capability-spec": "Not runtime authorization or sandboxing: it parses/scores capability specs and dependency graphs; enforcement is another layer.",
 "flux-policy-tester": "Not the FLUX VM itself (fluxvm/flux-vm-core): a test harness that verifies/fuzzes bytecode policies and conservation bounds.",
 "ternary-channel": "Not network transport or reliable delivery: in-process channel abstractions for ternary inter-room messaging only.",
 "bwt-compress": "Not a complete archiver or standard format (no zip/gzip interop): BWT + suffix array + MTF + RLE transform stages only.",
 "fibration-timing": "Not a scheduler or clock sync protocol: fiber-bundle/holonomy drift model for concurrent agent timing analysis.",
 "tauri-app-size-guardian": "Not a bundler or tree-shaker: it measures Tauri binary size against budgets and detects bloat; shrinking is your build config.",
 "cudaclaw": "Not portable CPU inference and not a CUDA toolkit: persistent GPU dispatch over a lock-free unified-memory queue, NVIDIA/Jetson-shaped.",
 "freecps-core": "Not classical probability/statistics and not a trained model: free-probability numerics with Monte-Carlo cross-validation and control experiments.",
 "plato-kernel": "Not a library to embed for one formula: the PLATO runtime binary (I2I server, constraint-checked commands, git-backed rooms).",
 "plato-lab-guard": "Not experiment tracking/MLflow: register a hypothesis, score one experiment by Achievement Loss; no run store or artifact versioning.",
 "ternary-entropy": "Not entropy estimation from samples (entropy-estimators): entropy analysis of known ternary strategy distributions.",
 "ternary-science": "Not a production library: experimental GPU-benchmark evidence for negative-space/ternary claims; read it as a lab notebook.",
 "wave-conservation": "Not wave PDE simulation (finite-difference-pde): spectral propagation on graphs where wave speed is sqrt(lambda2).",
 "delaunay-triang-rs": "Not 3D tetrahedral meshing or constrained Delaunay with segments: 2D Bowyer-Watson triangulation and Voronoi dual only.",
 "huffman-entropy": "Not arithmetic coding (arithmetic-code) and not a file format: Huffman variants plus entropy/Kraft calculations.",
 "plato-relay": "Not internet routing or message transport: fewest-hop relay choice over an in-memory trust graph.",
 "si-exocortex": "Not a vector database or LLM memory product: conservation-aware persistent cognitive substrate for multi-agent decisions.",
 "compression-algorithms": "Not production compression (use zstd) or format interop: from-scratch Huffman/arithmetic/BWT/LZ77 teaching implementations.",
 "flux-bridge": "Not a TrustZone implementation or hardware isolation: a FLUX-X to FLUX-C bridge protocol model for constraint enforcement.",
 "convex-rs": "Not nonconvex/global optimization (optimization-algorithms) and not LP at industrial scale: dense LP/QP/interior-point/proximal methods.",
 "flux-ast": "Not a parser, evaluator, or code generator: typed constraint syntax tree with severity/distributedness queries only.",
 "lau-electromagnetism": "Not full-wave EM simulation (FDTD/FEM) or antenna design: classical electrostatics/magnetostatics/Lorentz-force formulas.",
 "sheaf-coherence": "Not consensus/agreement itself: sheaf-Laplacian coherence measure for multi-agent belief alignment; acting on it is yours.",
 "plato-deadband": "Not the proved deadband bound (deadband-primitive): PLATO P0/P1/P2 priority governance with urgency scaling.",
 "plato-tile-search": "Not semantic/vector search: keyword-overlap plus domain matching over PLATO tiles, exact terms only.",
 "flux-registry-cli": "Not a package registry server or crates.io client: CLI to install/run pre-compiled FLUX agent policies.",
 "lau-information-geometry-agents": "Not general Riemannian geometry: Fisher metric/natural gradient for a few belief families in agent form.",
 "lau-information-geometry": "Not arbitrary statistical manifolds: Fisher/natural-gradient/geodesics for the 1-D normal family and exponential families only.",
 "si-conservation-enforcer": "Not LLM output filtering by content: FLUX bytecode conservation-law enforcement over declared quantities in outputs.",
 "ternary-replay": "Not event sourcing or time-travel debugging of live systems: deterministic replay of seeded agent experiments.",
 "flux-isa-std": "Not bare-metal (flux-isa-mini) and not hosted-general: std FLUX constraint VM sized for embedded Linux edge nodes.",
 "lau-algebraic-geometry": "Not numeric algebraic geometry/homotopy continuation or large ideals: Groebner/elimination for small polynomial systems.",
 "lau-measure-agents": "Not continuous measure theory or integration over R^n: finite-set sigma-algebras, measures, and interval/box volumes only.",
 "cfd-sim": "Not production CFD (no turbulence models, mesh import, or validation suite): Navier-Stokes/LBM-D2Q9/Euler/vortex teaching solvers.",
 "ternary-flux": "Not dataflow/stream processing frameworks: tracking ternary value propagation through a modelled system.",
 "ergodic-transport": "Not optimal transport solvers (Sinkhorn/EMD): Markov-chain ergodicity, mixing, Birkhoff bounds, Wasserstein drift of consumption.",
 "forge-subtitle": "Not speech recognition or subtitle editing: decomposes existing subtitles into tiles (SubForge pattern).",
 "ternary-graph": "Not general weighted graphs (graph-search-rs): edges are exactly {-1,0,+1}; Laplacians/label propagation assume that alphabet.",
 "zword-receipts": "Not a ledger/database: turns one sweep slice into a verifiable receipt chain in a configured format (stone-v1/qmr1/cellledger/cleanroom-v1).",
 "db-internals": "Not an embeddable database (use SQLite): B-tree/WAL/ARIES/optimizer internals to learn from, not to store production data.",
 "fleet-build": "Not CI and not cargo itself: agent-workflow CLI that builds/tests/fixes/pushes Rust crates; it will push, so point it carefully.",
 "fleet-math-c": "Not a Rust API: C-compatible math primitives for fleet agents; from Rust use the native math crates instead.",
 "lattice-crypto-rs": "Not production post-quantum crypto (use audited ML-KEM): LWE/Ring-LWE/Gaussian-sampling primitives for study and prototyping.",
 "plato-engine-block": "Not a game engine or PLATO server: atomic room runtime/universal agent-space interface block to compose.",
 "spectral-est": "Not FFT libraries or audio DSP chains: periodogram/Welch/AR(Yule-Walker)/Bartlett spectral estimation only.",
 "symplectic-opt": "Not general ODE integration (numerics-ode) or stiff systems: symplectic/Hamiltonian integrators with conservation tracking.",
 "ternary-causality": "Not causal discovery from observational data at scale: DAG/intervention/counterfactual machinery for ternary strategy systems.",
 "bid-engine": "Not a marketplace, payments, or anti-shill system: English/Dutch/sealed/Vickrey auction mechanics only.",
 "decision-tree-rs": "Not gradient boosting/random forests or large tabular ML: single ID3 tree with gain/Gini/pruning.",
 "edge-conservation": "Not the full declare-and-audit ledger (conservation-core): no_std small-binary conservation verification for edge deployment.",
 "evo-rs": "Not gradient-based training or hyperparameter services: GA/differential-evolution/NSGA-II/genetic-programming population search.",
 "fleet-midi-harmonizer": "Not a DAW, synth, or MIDI driver: four-part chord progressions from ternary vectors with voice-leading penalties.",
 "flux-algebra": "Not FLUX VM algebra or general abstract algebra: music-theory structures (HarmonicRing, PLR group, tropical semiring, TuningField).",
 "flux-vm-v3": "Not the profiled constraint VM (flux-vm-core) and not fluxvm: stack VM for range-constraint checking with SHA-256 hash chain.",
 "hodge-consensus": "Not agreement protocol/BFT: Hodge decomposition predicting which agent disputes are resolvable vs cyclic.",
 "interval-tree-rs": "Not a spatial index for points/rectangles (use rstar): 1-D interval stabbing/range/overlap queries.",
 "lau-free-probability-agents": "Not classical probability for agents: free convolution/semicircle/Marchenko-Pastur/R/S-transform machinery applied to agent systems.",
 "lau-quantum-topology": "Not quantum hardware or circuit simulation: anyons/braids/TQFT/modular categories as agent-reasoning formalism.",
 "plato-midi-bridge": "Reads no MIDI despite the name: 12-step clock distances, 5D-to-2D lattice projection, 109-value style-vector comparison.",
 "scheduling-rs": "Not OS/cron scheduling or calendar logic: job/flow-shop/branch-and-bound/priority-rule scheduling algorithms.",
 "agent-to-agent": "Explicitly not the A2A protocol: in-memory agent cards, HMAC-signed messages, sessions and routing, A2A-inspired only.",
 "flux-isa-mini": "Not hosted/embedded-Linux (flux-isa-std): minimal no_std FLUX constraint VM for bare-metal microcontrollers.",
 "lau-agent-thermodynamics": "Not physics simulation of real hardware: textbook Landauer/Carnot/Szilard/Jarzynski relations on a small agent model.",
 "lau-hodge-theory": "Not a general Hodge solver: constant forms on the flat n-torus only, where d=0 and every form is harmonic.",
 "memory-crystal": "Not exact recall, a database, or vector store: lossy reconstructive persistence; what returns is a reconstruction, not the record.",
 "plato-ghostable": "Not process supervision or garbage collection: active/ghost/resurrected lifecycle marking for tiles/agents.",
 "plato-room": "Not a chat room or collaboration server: knowledge as spectral graph of tiles with dependencies, failure-first reading.",
 "rusty-series": "Not streaming/forecasting services or seasonal Prophet-style models: decomposition, AR/ARMA/ARIMA, smoothing, change points, DFT.",
 "ternary-beacon": "Not service discovery (mDNS/Consul) or networking: discovery/presence protocol model with ternary filtering for fleet agents.",
 "ternary-checkpoint": "Not general model checkpointing (safetensors): ternary-weight checkpoints with 16x compression and Merkle integrity.",
 "ternary-muse": "Not a generative model: creative-generation/exploration scaffolding over ternary systems; output quality is the caller's.",
 "categorical-agents": "Not an agent runtime: symmetric-monoidal-category formalization of capabilities and protocol morphisms.",
 "cuda-instruction-set": "Not CUDA/PTX or GPU codegen (cuda-assembler): agent-native instruction set with confidence propagation and A2A encoding.",
 "drone-fleet-ternary": "Controls no hardware and uses no GPU: tiny CPU simulation of ternary drone-fleet coordination and last-writer-wins state.",
 "ergodic-theory": "Not Markov-chain transport/consumption control (ergodic-transport): measure-preserving maps, Birkhoff, entropy/mixing for finite systems.",
 "fleet-topology": "Not network monitoring: fleet graph cycles, Betti number, lowest-latency constraint routing, cycle parity check.",
 "flux-isa-edge": "Not bare-metal or minimal: async FLUX runtime for Jetson-class edge nodes with networking/PLATO sync/sensor pipelines.",
 "lau-approximation-theory": "Not ML function approximation: polynomial/spline interpolation, least squares, Chebyshev, Pade, Remez with error analysis.",
 "lau-conservation-laws": "Not the conservation ledger (conservation-core): small discrete Noether-charge/upwind finite-volume/bookkeeping checks.",
 "lau-dg-algebra": "Not homological algebra at scale: small finite-dimensional graded algebras as matrices, cohomology by rank, axiom checks; no minimal models.",
 "lau-game-theory-agents": "Not mechanism design for real markets: Nash/mechanism/evolutionary game theory for multi-agent interaction models.",
 "lau-harmonic-analysis": "Not audio production DSP: DFT/FFT, Fourier series, windows, Haar wavelet, periodograms, Laplace/Z transforms.",
 "lau-morse-theory": "Not computing persistence from raw point clouds (tda-rs): combinatorial Morse/Betti/persistence over Z/2 from critical points you supply.",
 "lau-resolvent-leverage": "Not large sparse eigensolvers: spectral/resolvent calculations on small dense generator matrices.",
 "persistence-agent": "Not large point-cloud TDA: Vietoris-Rips persistent homology for small clouds of agent actions.",
 "plato-nervous": "Not model training/distillation pipelines: room-specific distillation bookkeeping for the PLATO nervous system.",
 "queueing-theory": "Not load testing or capacity provisioning: M/M/1, M/M/c, Erlang and Jackson-network formulas to model before building.",
 "quilt-core": "Not the cellular runtime (quilt-cell): polyformalism core traits BIND/LINK/EFFECT/VIEW/TICK/FORGET on any substrate.",
 "quilt-edge-arch": "Not hosted Quilt: edge architecture with PSRAM ring buffers, pre-dispatch interception, zero-copy DMA assumptions.",
 "quilt-rust-vibe": "Not quilt-cell: 16 Q1.15 dials per cell, FNV-1a hashing, opcode runtime; deterministic no_std-friendly variant.",
 "robo-kalman-filter": "Not sensor fusion frameworks or SLAM: Kalman/EKF/UKF state-estimation filters; models and tuning are yours.",
 "ternary-ensemble": "Not ML ensembling of trained models: combining weak ternary agents into a stronger ternary decision.",
 "ternary-gauge-theory": "Teaching simulator only: Z3 lattice gauge theory in 2D with Metropolis Monte Carlo; not lattice-QCD production code.",
 "ternary-steganography": "Not encryption and not robust watermarking: hiding messages in ternary strategy noise; secrecy needs real crypto.",
 "west-african-math": "Not a general math library: West African traditions as computation (griot memory, Adinkra, palaver, Ishango, Yoruba base-20, Oware).",
 "codex-budget-guard": "Not general LLM cost management: budget enforcement specifically for OpenAI Codex CLI token limits and audit snapshots.",
 "fir-filter": "Not IIR/biquad or adaptive filtering: FIR design via windowed sinc with Hamming/Hann/Blackman windows.",
 "fleet-i2i-protocol": "Not network RPC or durable messaging: text-format agent messages with addressing and in-memory transport.",
 "fleet-midi-pulse": "Not audio clock sync or a sequencer: heartbeat timing layer (BPM, swing, tempo ramps, fermata) for fleet-midi.",
 "flux-ffi": "Not a Rust-facing API: unified C FFI surface over fleet math functions for non-Rust callers.",
 "flux-fracture": "Not sparse linear solvers: fractures constraint systems into independent blocks and merges per-block violation masks.",
 "forge-flux": "Not ETL/data pipelines: decomposes text/CSV/JSON/subtitles/code/audio into tiles for agent transform pipelines.",
 "graph-search-rs": "Not weighted-graph analytics beyond search: BFS/DFS/Dijkstra/Bellman-Ford/A*/topological sort/Tarjan SCC.",
 "heat-spectral": "Not heat-equation PDE grids (finite-difference-pde): graph heat diffusion, equilibration time, spectral filtering, Fiedler value.",
 "lau-a2a-protocol": "Not transport and not the A2A standard: PLATO agent message types, HMAC signing, in-memory directory.",
 "lau-async-tick": "Explicitly not async: synchronous tick-based task engine with priority queues; no futures, no executor.",
 # --- lane A2 2026-12-27: real when_NOT for outside-role canonical ---
 "agent-homeostasis": "Not a general control/autoscaling library: homeostatic control model for AI agents only; use a PID/control crate for plant control.",
 "b-tree-rs": "Not an embedded database or B+tree storage engine (use sled/redb): an in-memory B-tree of order t for learning/embedding.",
 "ba-capacity": "Not a general information-theory toolkit: Blahut-Arimoto channel-capacity estimation for state-conditioned channels only; see channel-capacity for the discrete memoryless case.",
 "branch-rct": "Not sequential/anytime-valid testing (use e-process): stratified randomized branch experiments with fixed-horizon analysis.",
 "cellular-automata-rs": "Not a general simulation framework: elementary (Wolfram-rule) cellular automata only.",
 "cfg-construct": "Not a compiler or decompiler: control-flow graph construction from existing code/bytecode only.",
 "channel-capacity": "Not channel coding/decoding (use ecc-codes): Shannon capacity of discrete memoryless channels only; state-conditioned case is ba-capacity.",
 "coboundary-core": "Not a general sparse-linear-algebra library: one operator L = delta^T delta on graphs (coboundary/Laplacian structure) only.",
 "collision-detect": "Not a physics engine (no dynamics/response): broad+narrow-phase collision detection queries only.",
 "compress-lz77-rs": "Not a production compressor or gzip/zstd interop: LZ77 sliding-window teaching implementation; static Huffman is compress-huffman-rs, RLE is compress-rle-rs.",
 "compress-rle-rs": "Not general compression (use zstd): run-length encoding only, wins only on long runs.",
 "consensus-raft": "Not a turnkey Raft cluster or etcd replacement: Raft building blocks you drive yourself (transport, storage, timers are yours).",
 "conservation-protocol": "Not a transport/gossip layer: agent communication modelled via Laplacian gossip/conservation only.",
 "conservation-sheaf-flow": "Not the declare-and-audit ledger (conservation-core): vector diffusion on a graph with conservation structure only.",
 "constraint-mux": "Not a general serial/IO multiplexer for production hardware: constraint-framed serial multiplexing model only.",
 "constraint-schedule": "Not a general job scheduler or CP-SAT replacement: constraint-satisfaction scheduling for agent tasks only.",
 "crate-graph": "Not a build system: dependency-graph analysis of Rust crates only; it does not compile or publish anything.",
 "crystal-lattice": "Not materials simulation (no DFT/MD): crystallographic data structures with unit cells only.",
 "dodecet-encoder": "Not a motor driver: 12-bit angle / three-phase current encoding math only; hardware control belongs elsewhere.",
 "eisenstein-bench": "Not a production dependency: benchmark suite comparing exact Eisenstein arithmetic; the library is eisenstein.",
 "eisenstein-quantize": "Not float vector quantization/ANN: hexagonal A2/Eisenstein lattice quantization only; splat pruning is splat-lattice.",
 "extensive-form": "Not normal-form/matrix games or RL: extensive-form game trees with backward induction only.",
 "fair-shake": "Not a general RNG or lottery service: fair, auditable selection among given options only.",
 "feistel-net": "Teaching toy: not cryptography. Never protect data with it; use a real AEAD cipher.",
 "fleet-dedup": "Not content dedup of files/tiles (plato-tile-core): detects duplicate and near-duplicate repos in the fleet only.",
 "flux-confidence": "Not a probability/statistics library: a single confidence value in [0,1] with flux semantics only.",
 "flux-hdc": "Not a general hyperdimensional-computing library (superinstance-hdc-core): hyperdimensional constraint matching for flux only.",
 "flux-importer": "Not a Rust compiler: Flux bytecode to synthetic MIR translation only.",
 "flux-keeper": "Not a process supervisor/systemd replacement: health checks with failure limits for flux services only.",
 "flux-stigmergy": "Not a message broker: stigmergic (environment-mediated) communication model for agents only.",
 "flux-telepathy": "Not network transport: in-memory agent-to-agent messages with priority only; cross-process needs a real transport.",
 "flux-trust": "Not identity/authentication: a table of trust scores only; it verifies nothing.",
 "forge-data": "Not a general ETL/dataframe tool: structured data decomposition into tiles for the forge pipeline only.",
 "freecps-cli": "Not the library: command-line interface to freecps only; embed freecps-core for programmatic use.",
 "groovemesh-plr": "Not a general group-theory library: PLR group algebra for collaborative music/groove only.",
 "grove-compiler": "Not a general-purpose compiler: season-based compiler pipeline with stack-machine target for grove only.",
 "harmony-core": "Not music harmony (jazz-voicing-engine): flow-state detection for agents only.",
 "hodge-belief-rs": "Not belief revision/Bayesian updating: Hodge decomposition of belief systems on graphs only; consensus obstruction is hodge-consensus.",
 "jazz-voicing-engine": "Not a DAW or general music-theory library: jazz piano voicing generation only.",
 "knowledge-vault": "Not a production vector database: standalone knowledge vault with vector search for local/agent use only.",
 "ksim": "Not a general PDE solver: 1D Kuramoto-Sivashinsky spectral simulation only; finite-difference grids are finite-difference-pde.",
 "lau-algebraic-topology": "Not computational topology at scale (tda-rs/persistence-agent): fundamental algebraic-topology textbook constructions only.",
 "lau-chaos-theory": "Not a forecasting library: chaos theory and nonlinear dynamics textbook models only.",
 "lau-matrix-analysis": "Not a BLAS/LAPACK replacement (use nalgebra/faer): dense matrix decompositions, norms and perturbation textbook routines only.",
 "lau-optimal-transport-agents": "Not production optimal transport (sinkhorn-core): optimal-transport theory framed for agents only.",
 "lau-sheaf-spectrum": "Not graph spectral gap estimation (spectral-gap): spectral sheaf theory constructions only.",
 "lau-stochastic-geometry": "Not GIS/spatial statistics: stochastic geometry for agent uncertainty only.",
 "line-sweep-rs": "Not a GIS/geometry engine (use geo): computational geometry via line sweep for the covered predicates only.",
 "lotka-volterra-agents": "Not ecological forecasting: generalized Lotka-Volterra dynamics as a multi-agent model only.",
 "modem-core": "Not an SDR/radio stack: digital modulation math only; it drives no hardware.",
 "network-science": "Not a graph database or networkx replacement at scale: network-science measures/models in Rust only.",
 "noether-guard": "Not a general linter: physics/conservation-law linting of code only.",
 "palaver-math": "Not a consensus protocol implementation: pure-math library for palaver consensus only; transport/voting live elsewhere.",
 "penrose-ks": "Not a general pattern-formation solver: Swift-Hohenberg pattern formation on Penrose tilings only.",
 "perception-core": "Not computer vision/sensor perception (agent-perception schedules looking): multi-track MIDI encoding and convergence only.",
 "plato-audio-jepa": "Not a trained JEPA model or audio ML framework: audio spectrum/rhythm/deadband features for PLATO only.",
 "plato-constraints": "Not a constraint solver (constraint-schedule/convex-rs): constraint assertion checking for PLATO only.",
 "plato-distill": "Not model training/distillation: progressive knowledge-distillation tracking for PLATO only.",
 "plato-filter": "Not audio production DSP: digital signal-processing filters for the PLATO signal chain only; FIR design is fir-filter.",
 "plato-fleet-graph": "Not a general graph library (graph-search-rs): PLATO fleet graph engine only.",
 "plato-i2i": "Not a general messaging protocol: PLATO I2I inter-agent protocol only.",
 "plato-predict": "Not ML forecasting: simple forecasts for a PLATO value only.",
 "plato-room-context": "Not an LLM context manager for arbitrary apps: context-window management for PLATO rooms only.",
 "plato-room-persist": "Not a durable database: in-memory key-value store for PLATO rooms; data does not survive restart by design.",
 "plato-runtime-kernel": "Not an OS/kernel: PLATO room records and checks runtime only.",
 "plato-ternary-bridge": "Not a general sensor bridge: bridges PLATO room sensor values to ternary only.",
 "plato-tile-cache": "Not a general cache (use moka/quick-cache): LRU cache with TTL for PLATO tiles only.",
 "plato-tile-current": "Not tile storage (plato-tile-store): CurrentLayer adapter for PLATO tiles only.",
 "plato-tile-dedup": "Not exact tile dedup (plato-tile-core): 4-stage question-similarity detection for PLATO only.",
 "plato-tile-query": "Not a query engine/database: builds descriptions of tile queries for PLATO only.",
 "plato-tile-scorer": "Not a ranking/ML scorer: multi-signal tile scoring with controversy for PLATO only.",
 "plato-tile-split": "Not a general text splitter for RAG: text chunking into PLATO tiles only.",
 "plato-tile-store": "Not a general object store: immutable tile storage with versioning for PLATO only.",
 "plato-tile-validate": "Not schema validation for arbitrary data: tile quality validation pipeline for PLATO only.",
 "plato-timing": "Not a general clock/scheduler (tempo-core is the beat clock): beat clock with energy-driven timing for PLATO only.",
 "population-scaling": "Not population genetics/ecology inference: simulate cyclic-strategy game agents and scaling only.",
 "pythagorean48": "Not float geometry: sixty exact directions in six families (Pythagorean48) only; snapping is constraint-theory-core.",
 "qprobe": "Not a test framework: question-grid calibration for software artifacts only.",
 "quilt-adapters": "Not standalone adapters: substrate adapters proving the Quilt model only; the runtime is quilt-cell.",
 "quilt-async": "Not a general async runtime (use tokio): Quilt async primitive only.",
 "quilt-bridges": "Not network bridges: Quilt bridge primitives between substrates only.",
 "quilt-c": "Not a C library for general use: the Quilt cell-fabric runtime in C form only.",
 "quilt-cycle": "Not a general garbage collector: collector where the 5 Quilt cycle rules apply only; see quilt-gc.",
 "quilt-doubleentry": "Not accounting software: Quilt DoubleEntry primitive only; conservation ledger is conservation-core.",
 "quilt-error": "Not a general error-handling library (use thiserror/anyhow): Quilt error types only.",
 "quilt-eval": "Not a general expression evaluator: Quilt Eval primitive only.",
 "quilt-fs": "Not a filesystem: Quilt FS primitive over cells only.",
 "quilt-link": "Not a system linker: .qm module linker for Quilt only.",
 "quilt-net": "Not networking transport: Quilt Net primitive only.",
 "quilt-react": "Not a UI framework: Quilt React primitive (reactive cells) only.",
 "quilt-state": "Not a database: atomic file I/O and JSONL persistence for Quilt state only.",
 "quilt-time": "Not a time/date library (use chrono/time): Quilt Time primitive only.",
 "quilt-types": "Not the runtime (quilt-cell): the declaration layer of Quilt only.",
 "quilt-vibe": "Not a general heuristic library: Quilt Vibe primitive only.",
 "quilt-watch": "Not a file watcher (use notify): Quilt Watch primitive over cells only.",
 "quilt-zoo": "Not a production dependency: Quilt Zoo of example primitives only.",
 "rate-distortion": "Not a codec (entropy-codec compresses): rate-distortion theory calculations only.",
 "reg-alloc": "Not a compiler backend: register allocation with liveness analysis as a standalone algorithm only.",
 "robo-kinematics": "Not a robotics framework (ROS/moveit): robot kinematics math only; it drives no hardware.",
 "robo-pid-control": "Not a motor controller: PID with anti-windup/bumpless transfer math only; ternary variant is ternary-pid.",
 "robo-slam-core": "Not a production SLAM system: simultaneous localization and mapping core math only, no sensor drivers.",
 "secret-share": "Teaching toy: must not protect real secrets. Use a vetted secret-sharing implementation for anything real.",
 "sheaf-agents": "Not sheaf coherence checking (sheaf-coherence): cellular sheaf framework for multi-agent systems only.",
 "si-commitment-scheme": "Teaching toy: must not protect real commitments. Use a vetted cryptographic library against adversaries.",
 "si-flux-compiler": "Not a general compiler: FLUX bytecode assembler/disassembler only.",
 "si-homomorphic-hash": "Teaching toy: must not protect real data. Homomorphic-hash construction for learning only.",
 "si-merkle-tree": "Not a transparency-log service: RFC 6962 Merkle tree proofs only; hashing alone is ternary-hash/blake3.",
 "si-plato-core": "Not the PLATO runtime: Rust implementation of PLATO core types only.",
 "si-secret-sharing": "Teaching toy: must not protect real secrets; see secret-share. Use vetted implementations for real shares.",
 "si-zero-knowledge": "Teaching toy: must not protect real statements/witnesses. Use a vetted ZK library for anything adversarial.",
 "silo-core": "Not a general algebra library: pure Z3 (ternary) math for the silo model only; balanced ternary algebra is trit-algebra.",
 "simulated-anneal": "Not global optimization with guarantees (convex-rs for convex problems): simulated annealing heuristic framework only.",
 "slackwater-lattice-core": "Not a general lattice library: high-performance Eisenstein lattice structure for Slackwater only; exact arithmetic is eisenstein.",
 "solid-mechanics": "Not FEA software: solid-mechanics formulas/models in Rust only.",
 "sonar-vision-physics": "Not sonar hardware processing: deterministic underwater sonar physics model only.",
 "spectral-fleet": "Not graph lambda2 estimation (spectral-gap): spectral graph theory for AI fleet analysis only.",
 "spectral-graph-v2": "Not the certified estimator (spectral-gap-cert): spectral graph theory v2 toolkit only.",
 "spreadsheet-formulas": "Not a spreadsheet application: formula engine for the SuperInstance sheet model only.",
 "stitch-substrate": "Not an application framework: a tiny language-portable substrate primitive for stitch only.",
 "superinstance-core": "Not a game engine/ECS framework (use bevy_ecs): a small entity-component store for SuperInstance only.",
 "superinstance-ffi": "Not a general FFI toolkit: small C-callable math functions only.",
 "superinstance-hdc-core": "Not ML embeddings: hyperdimensional computing core for bit-level vectors only; flux matching is flux-hdc.",
 "swmidi": "Not a MIDI library for instruments: Tensor-MIDI binary packing format only.",
 "t-minus": "Not a job scheduler: T-minus event coordination for multi-agent systems only; calibration math is tminus-core.",
 "tack-and-tell": "Not a blockchain/database: an append-only hash-linked ledger of records only.",
 "tempo-core": "Not audio playback/DAW timing: beat clock, tempo map and timing math only; PLATO variant is plato-timing.",
 "ternary-attention": "Not a transformer/ML framework: attention mechanisms adapted for ternary values only.",
 "ternary-bayesian": "Not general Bayesian inference (use a PPL): Bayesian inference for ternary variables only.",
 "ternary-bloom-filter": "Not exact membership: bloom filter with an allowed false-positive rate for ternary keys only; hashing is ternary-hash.",
 "ternary-compression": "Not general byte compression (entropy-codec/zstd): compress ternary sequences only.",
 "ternary-coordination": "Not a consensus protocol (ternary-consensus simulates voting): formal {-1,0,+1} coordination model only.",
 "ternary-curriculum": "Not an ML training framework: curriculum learning for ternary agents only.",
 "ternary-dispatch": "Not a GPU runtime: async dispatch model of ternary-packed GPU work only; it launches no kernels.",
 "ternary-distributed": "Not a distributed-systems framework: distributed primitives for ternary fleets only.",
 "ternary-gc": "Not a language garbage collector: garbage-collection model for GPU memory in ternary systems only.",
 "ternary-harbor": "Not container orchestration: harbor pattern for agent docking only.",
 "ternary-kernel-launch": "Not CUDA: CPU-side model of GPU kernel launching only.",
 "ternary-lease": "Not a distributed lock service (etcd/consul): distributed lease management model for GPU resources only.",
 "ternary-matrix": "Not a linear-algebra library (use nalgebra): matrix operations optimized for ternary entries only.",
 "ternary-memory": "Not a database/memory allocator: memory systems model for ternary agents only.",
 "ternary-mirror": "Not replication/HA software: state mirroring model for GPU clusters only.",
 "ternary-noise": "Not noise generation for audio/graphics: study the effect of noise on ternary systems only.",
 "ternary-pack": "Not general bit-packing/serialization: experimental bit-packing of ternary {-1,0,+1} values only.",
 "ternary-pid": "Not a motor controller: ternary PID controller with anti-windup math only; float PID is robo-pid-control.",
 "ternary-priority-queue": "Not a general priority queue (std BinaryHeap): priority queue for GPU kernel scheduling model only.",
 "ternary-prophet": "Not ML forecasting: prediction/forecasting with uncertainty for ternary systems only.",
 "ternary-retry": "Not a general retry/backoff library: retry policy model for GPU kernel work only.",
 "ternary-scheduling-v2": "Not an OS/job scheduler: advanced scheduling with ternary priorities model only.",
 "ternary-search-rs": "Not a search engine: high-performance ternary vector search server only.",
 "ternary-semaphore": "Not OS synchronization: ternary semaphore model for GPU resources only.",
 "ternary-sketch": "Not exact counting: ternary sketch data structure (approximate) only.",
 "ternary-tensor": "Not an ML tensor library (use ndarray/candle): tensor operations for ternary multi-dimensional data only.",
 "ternary-transfer": "Not ML transfer learning: transfer learning model for ternary agents only.",
 "ternary-transform": "Not FFT/DSP transforms: transform theory for ternary data only.",
 "ternary-trees": "Not general ML (decision-tree-rs is the single ID3 tree): decision trees/forests for ternary features only.",
 "ternary-version": "Not semver: version vectors with ternary comparison only.",
 "ternary-wasm": "Not a WASM runtime: ternary agent system compiled to WASM only.",
 "tile-refiner": "Not tile storage (plato-tile-store): raw tiles to structured artifacts refinement only.",
 "tminus-core": "Not event coordination (t-minus): prediction and calibration math for T-minus only.",
 "tool-judge": "Not a sandbox/security boundary: deterministic command-permission rails for agents only; enforcement must live outside the agent.",
 "topo-merge": "Not CRDT merge (constraint-crdt): topological merging of agent belief only.",
 "training-throttle": "Not an ML training framework: ML training backpressure controller only.",
 "triple-snap": "Not sensor fusion and not ternary snapping: snaps a noisy 2-D direction to the nearest exact Pythagorean triple (a/c,b/c); exact rational orientation for sensor drivers is sensor-geometry, direction snapping to the 48 directions is pythagorean48.",
 "trit-algebra": "Not float arithmetic: balanced ternary as one algebra only; cell populations are ternary-cell.",
 "undisguise": "Not model auditing at scale: are-these-two-networks-the-same checks for small networks only.",
 "uv-cache-guardian": "Not a package manager: resource-aware caching guardian for uv only.",
 "which-way": "Not causal inference: how strongly a push moves a system (sensitivity) only.",
 "zword-receipts-mcp": "Not the receipt library (zword-receipts): the receipt chain exposed over MCP only.",
 # --- lane B2 2026-12-27: real when_NOT for remaining outside-role (quilt skipped) ---
 "agent-riff-v4": "Not a music-generation or agent framework: snowball generation-4 spec-evolution/memory experiment (musician-soul integration, crates-as-phrases).",
 "bridgekeeper": "Not a general inference server or proxy: resident daemon fronting the WSL NPU bridge (Lemonade + FastFlowLM) on loopback with fail-fast upstream health.",
 "by-bearing": "Not navigation, GPS, or rangefinding hardware: distance-from-direction-alone estimation that honestly refuses when it cannot be known.",
 "cocapn-glue-core": "Not a general RPC/wire protocol: cross-tier glue unifying the FLUX ISA packages for the Cocapn fleet specifically.",
 "fleet-bottle": "Not a message broker or transport: the fleet's bottle-protocol inter-agent messaging convention only.",
 "fleet-conservation": "Not conservation-law verification (use conservation-core/verify): tracks generation (gamma) and innovation (eta) scores for agent operations.",
 "fleet-coordinate": "Not a graph library (use graph-search-rs): agent-graph checks - planar rigidity, neighbour agreement, 48-direction table, beam moments.",
 "fleet-warden": "Not general disk-usage tooling or safe for arbitrary trees: automated cleanup daemon scoped to WSL development environments.",
 "flux-contracts": "Deprecated - do not pick for new work: frozen FLUX OS shared trait definitions; use the current FLUX ISA crates instead.",
 "flux-isa-thor": "Not bare-metal/minimal FLUX (flux-isa-mini) or hosted std (flux-isa-std): edge-machine runtime with bytecode VM, batch CSP and sonar physics over HTTP.",
 "lau-categorical-homotopy": "Not a proof assistant or HoTT library: paths/groupoids/higher inductive types modelled as agent communication protocols, teaching-scale.",
 "lau-construct-cli": "Not a TUI framework or deployment tool: ASCII status-panel data types plus an in-memory room deployment list for a PLATO construct.",
 "lau-contact-agents": "Not differential-geometry computation at scale: contact manifolds/Reeb fields/Legendrian submanifolds as agent-dynamics models, small and exact-ish.",
 "lau-leverage-singularity": "Not physics simulation: singularity-topology leverage model (spinning-top centre, dependency on periphery) for fleet reasoning.",
 "lau-quipu": "Not a tensor library or database: quipu-themed integer store as base-10 digit knots on a tree of named cords.",
 "lau-supergeometry": "Not a general superalgebra CAS: Z2-graded algebras, supercommutators, Berezinian and supermanifolds as agent state spaces, teaching-scale.",
 "midi-flux-bridge": "Not a MIDI library, DAW, or audio clock: turns per-agent beat timing into wait/signal instruction lists and replays them.",
 "monge-rs": "Not a geometry engine (use geo/line-sweep-rs): Monge homothetic centres, radical axes, zero-holonomy consensus, Pythagorean48 checks.",
 "oxide-conservation": "Not a ledger or conservation solver: compares a quantity before/after a computation and tracks accumulated drift only.",
 "plato-mythos-bridge": "Not monitoring infrastructure: bridge between the PLATO monitoring/signal chain and six cultural math traditions.",
 "plato-tile-room-bridge": "Not tile storage (plato-tile-store) or a room engine: adapter flowing tiles into rooms and room emissions back to tiles.",
 "qthe": "Not a voting/consensus protocol (ternary-consensus): settled-vote weights, one byte each, whole numbers, plus an explicit not-known-yet state.",
 "si-security-audit-room": "Not a security scanner or audit service: PLATO security-audit room as a Rust engine block for the fleet's own checks.",
 "slackwater-flux-core": "Not a game engine: Slackwater foundation crate - flux state, event routing, lifecycle orchestration for that game system.",
 "spreadsheet-plr-bridge": "Not a spreadsheet application (spreadsheet-formulas): small triad spreadsheet with PLR formulas and a voice-leading budget.",
 "superinstance-keel": "Not an agent runtime or framework: field-effect foundation ('the yard you step into') the fleet's agent crates build on.",
 "ternary-fleet-integration": "Not ternary math itself (ternary-* crates) or fleet infra: bridge wiring ternary voting/entropy/metrics into Forgemaster api-gateway/event-bus/log-aggregator.",
 "ternary-mud": "Not a MUD server or game engine: ternary room graph with Dirichlet atmosphere solver and repeat-visit lostness score.",
 # --- catalog-next 2026-12-27: next generic by downloads, desc-supported ---
 "plato-unified-belief": "Not a probability calculus or Bayesian updater: confidence, trust and tile weight collapsed into one underlying score, so the three cannot be recovered separately.",
 "plato-afterlife": "Not backup, archival storage, or agent restart: dead agents persist only as decaying knowledge tiles, by design lossy.",
 "plato-relay-tidepool": "Not a standalone router or message broker: an async-buffer adapter for plato-relay trust-weighted routing only.",
 "ct-demo": "Not the production constraint-theory core (constraint-theory-core): a demo of Pythagorean triple snapping via sorted-Vec binary search.",
 "flux-verify-api": "Not a theorem prover or fact-checking service: it proves/disproves claims only as far as its mathematical traces reach.",
 "flux-provenance": "Not general supply-chain provenance (SLSA/in-toto) or a transparency log: Merkle provenance for fleet verification traces only.",
 "plato-instinct": "Not a learned policy or RL agent: a merged flux-instinct/cuda-genepool instinct engine gated by plato-constraints assertions.",
 "fenwick-tree-rs": "Not an order-statistics tree or range-min structure: Fenwick/BIT prefix sums and range updates (incl. 2D) only; use segment-tree-rs for min/max/gcd queries.",
 "a2ui-protocol": "Not a UI framework or renderer: an agent-to-UI protocol definition (components/events), so something else must render it.",
 "aho-corasick-rs": "Not regex or fuzzy matching: exact multi-pattern string matching via Aho-Corasick automaton only.",
 "forge-code": "Not a compiler, parser, or code search index: it decomposes code into Plato tiles for agents.",
 "red-black-tree-rs": "Not a concurrent or persistent map: a single-threaded left-leaning red-black BST with rank/order statistics.",
 "ast-builder": "Not a parser or language front end: typed AST construction, visitor and traversal for compiler infrastructure you supply the grammar for.",
 "fleet-bridge": "Not a general API gateway or message bus: a bridge between this fleet and external systems, fleet-shaped.",
 "lau-vibe-field": "Not a CUDA/cuDNN binding or GPU math library: the PLATO vibe field as a compute primitive, analogy-first.",
 "thermodynamics": "Not process/chemical engineering simulation: ideal-gas, Carnot, entropy and heat-engine textbook thermodynamics only.",
 "agent-rhythm": "Not audio beat tracking or a metronome: cadence/tempo/polyrhythm pattern analysis over agent activity.",
 "lau-grand-unification": "Not physics unification or a spectral-triple CAS: 14 executable theorems projected from one spectral triple, teaching-scale.",
 "sheaf-spectral": "Not general sheaf cohomology (sheaf-cohomology): sheaf Laplacian, diffusion on sheaves and spectral sheaf theory.",
 "agent-manifest": "Not service discovery or deployment config: agent manifest/capability descriptors that you define, validate and compose.",
 "causal-graph": "Not causal inference or effect estimation: DAG structure only (topological sort, reachability, ancestor/descendant queries).",
 "ct-berggren": "Not a general number-theory library: Berggren ternary tree generation of Pythagorean triples from (3,4,5) only.",
 "holonomy-bounded": "Not a general drift bound for arbitrary lattices: the Bounded Drift Theorem for Eisenstein lattice snap operations only.",
 "lau-a2ui": "Not a renderer or UI toolkit: rendering-system-agnostic agent-to-UI state representation only.",
 "ternary-cli": "Not a library to embed: a CLI (evolve/classify/benchmark/verify/visualize) for the ternary agent ecosystem.",
 "ternary-compiler": "Not a general compiler or bytecode VM: compiles ternary strategy descriptions into optimized lookup tables only.",
 "ternary-federated": "Not privacy-preserving ML (no DP/secure aggregation claim): ternary populations sharing strategy insights without raw data.",
 "zeitgeist-protocol": "Not a general consensus or gossip protocol: the FLUX transference specification and its reference implementation.",
 "avl-tree-rs": "Not a B-tree or disk index: in-memory AVL self-balancing BST with rotations and balance-factor tracking.",
 "avoidance-cascade": "Not a general anomaly detector: models and detects the avoidance-cascade phenomenon in ternary agent systems specifically.",
 "ct-warp": "Not a CUDA kernel library: warp-level GPU primitives (cooperative search, ballot, shuffle) for constraint theory.",
 "hermes-construct": "Not a general OS shell or kernel: a tile-operating shell kernel shaped for Oracle ARM.",
 "insight-engine": "Not an experiment tracker or AutoML: a self-iterating discovery runtime where experiments breed experiments, with no stated stopping guarantee.",
 "lau-agent-dream": "Not memory consolidation with guarantees: the idle-agent dream cycle as a modelled process.",
 "lau-agent-organism": "Not a production agent runtime: a thermodynamically/cohomologically framed agent organism, model-first.",
 "lau-agent-shell": "Not a terminal emulator or shell: a PLATO agent in a room with a game character on the outside.",
 "lau-agent-unify": "Not a general type system: unifies room-ensign and git-native agent types only.",
 "lau-free-probability": "Not classical probability or random-matrix numerics at scale: free probability (noncommutative CLT, R-transform) for agent populations; lau-free-probability-agents is the belief-matrix variant.",
 "lau-memory-tiles": "Not a vector store or RAG memory: agent memory as tiles (observations/actions/thoughts/decisions/dreams).",
 "lau-network-science": "Not large-scale graph analytics: network-science models, centrality, community detection and epidemic spreading at teaching/agent scale.",
 "lau-shell-lifecycle": "Not process supervision (systemd/supervisord): shell spawn-to-death lifecycle with self-assembling DNA pathways, fleet-shaped.",
 "lau-sia2-engine": "Not a general inference engine: the SIA2 self-improving spectral-architecture engine specifically.",
 "lau-singular-spde": "Not an SPDE solver: singular SPDE/regularity-structures formulation of agent learning dynamics, model-first.",
 "ternary-room": "Not a chat room or pub/sub: a multi-agent ternary room abstraction with doors and event history.",
 "ternary-spreadsheet": "Not a general spreadsheet engine (spreadsheet-engine): core logic where every cell is a ternary intelligence.",
 "ternary-tidelight": "Not a scheduler or clock sync protocol: temporal rhythm/timing coordination across the ternary fleet.",
 "agent-counterpoint": "Not music composition software: multi-agent coordination modelled as species counterpoint.",
 "agent-dna": "Not genomics: agent genetic traits, crossover and mutation for evolutionary agent selection.",
 "agent-shadow": "Not APM/tracing (OpenTelemetry): shadowing, replay and analysis of agent behavior specifically.",
 "ai-pasture": "Not farm management software: a farming/agriculture simulation layer for the Lau game.",
 "capability-pushdown": "Not feature flags or A/B testing: device capability tiering and graceful degradation for Rust.",
 "concrete-token-demo": "Not a JEPA implementation to build on: a demo using local Liquid AI models.",
 "ct-bench": "Not a general benchmark harness (criterion): reproducible constraint-theory benchmarks (snap/holonomy/deadband/distribution) across its backends.",
 "ct-core-ext": "Not the core itself (constraint-theory-core): extensions only - adaptive deadband, multi-constraint intersection, snap diagnostics.",
 "ct-cuda-prep": "Not production CUDA kernels: GPU-ready snap kernels that are compile-verified with CPU fallback and PTX analysis.",
 "ct-geometry": "Not general computational geometry: triangulation/Voronoi/neighbourhood graphs on the Pythagorean manifold only.",
 "edge-guardian": "Not cloud cost management: tracks serverless resource usage and enforces cold-start budgets only.",
 "error-forest": "Not error-correcting codes for data (ecc-codes): ecological signaling networks modelled as error-correcting codes.",
 "evolution-ternary": "Not general evolutionary computation (evo-rs): evolutionary dynamics on ternary strategy spaces only.",
 "evolving-sheaf": "Not static sheaf cohomology: evolving sheaves for time-varying data analysis.",
 "ferment-constraints": "Not a constraint solver: constraint satisfaction as fermentation, an analogy model (sourdough/server fleets).",
 "flux-index": "Not a search engine (tantivy/elasticsearch): a small inverted index with TF-IDF, posting lists and prefix queries.",
 "forge-text": "Not NLP or summarization: decomposes text into tiles for Plato agents.",
 "lau-a2ui-protocol": "Not a UI renderer: the wire format for multi-target agent-to-UI state rendering only.",
 "lau-conservation-guard": "Not a general budget/ledger system (conservation-core): budget enforcement for the LAU construct's conservation units.",
 "lau-construct-integration-v2": "Not a library: integration tests verifying Wave 10-11 crates compose with Wave 8-9 crates.",
 "lau-derived-topos": "Not a category-theory CAS: elementary topos theory and derived functors for agent knowledge systems, teaching-scale.",
 "lau-evolutionary-computation": "Not a maintained EC framework: GA/DE/NSGA-II/genetic programming and fitness landscapes at teaching scale; evo-rs is the sibling.",
 "lau-intention": "Not autograd for ML (no tensors/gradients): an intention runtime, PLATO's autograd analogy for agent intentions.",
 "lau-kahler-geometry": "Not numerical Kahler geometry: Kahler geometry as agent state spaces, model-first.",
 "lau-penrose-growth": "Not a tiling renderer or quasicrystal library: Penrose tiling/golden-spiral growth as deterministic aperiodic structure.",
 "lau-probability-theory": "Not a statistics library for production inference: distributions, limit theorems, Bayesian inference, hypothesis testing and MCMC at teaching scale.",
 "lau-ricci-flow-agents": "Not geometric Ricci flow: discrete Ollivier-Ricci curvature on agent similarity graphs for population evolution.",
 "lau-self-modeling": "Not model-predictive control: self-modeling cybernetic manifold / PLATO agent loop as categorical trace.",
 "lau-sheaf-cohomology": "Not sheaf diffusion (sheaf-spectral): cellular sheaf cohomology - coboundary operators, sheaf Laplacians, cohomology computation.",
 "meta-agent": "Not an agent framework: a coordinator dispatching tasks by capabilities, load and dependency graphs.",
 "nautic-sensors": "Not a marine electronics stack or certified autopilot: NMEA 0183 parsing, PID autopilot, bathymetry and sensor abstraction for marine applications.",
 "numerics-interp": "Not extrapolation or scattered-data interpolation: 1-D linear/Lagrange/cubic-spline/barycentric interpolation, pure Rust, no dependencies.",
 "plato-sim-bridge": "Not a simulator: a bridge turning fleet-simulator patterns into PLATO training tiles.",
 "session-miner": "Not general log analytics: mines OpenClaw session transcripts for behavioral patterns and automation recommendations.",
 "snapkit": "Not a general geometry/signal toolkit: zero-dependency Eisenstein snap, spectral analysis, temporal grids and connectome detection, no_std compatible.",
 "starter-shell": "Not a shell implementation to ship: a starting shell scaffold for an application.",
 "ternary-agent": "Not an agent runtime: core ternary agent types with avoid/explore/choose states only.",
 "ternary-captain": "Not fleet orchestration infrastructure: captain/leadership pattern for ternary fleet coordination.",
 "ternary-compiler-optimizer": "Not a compiler (ternary-compiler): optimization passes for ternary bytecode only.",
 "ternary-symbiont": "Not a general multi-agent framework: symbiosis patterns (mutualism/parasitism/commensalism) for ternary agents.",
 "agent-identity": "Not an identity provider or PKI: agent identity, key management and trust verification, fleet-shaped; not a substitute for audited crypto identity.",
 "caching-service": "Not a distributed cache (redis/memcached): generic in-memory LRU cache with TTL and stats.",
 "cocapn-explain": "Not a full explainability platform: feature importance, SHAP-like attribution and decision trees for decisions.",
 "cosmic-web": "Not cosmology simulation: fleet agents as large-scale cosmic structure, an analogy model with LSS statistics.",
 "ct-holonomy": "Not general holonomy/parallel transport: holonomy measurement (angular deficit, Berry-phase analogy) on the Pythagorean manifold.",
 "edge-detector": "Not a computer-vision pipeline: edge detection algorithms for signal and image processing only.",
 "energy-budget": "Not energy-market or grid software: energy budget calculation and tracking utilities.",
 "fleet-coordinator": "Not Kubernetes or a job scheduler: fleet node registration, health, task assignment and load balancing for this fleet.",
 "free-probability": "Not classical probability: free probability computations with random matrices; lau-free-probability is the agent-population variant.",
 "grove-ast": "Not a general AST library: AST types and balanced-ternary primitives for the Grove compiler ecosystem.",
 "lau-adinkra": "Not physics/supersymmetry computation: Adinkra symbols as compressed behavioral signatures for PLATO agents.",
 "lau-affordance": "Not an RL environment or curriculum framework: affordances as environment-as-teacher for agents.",
 "lau-agent-runtime": "Not a sandboxed/production runtime: self-compiling agents that build their own interpreters and compilers.",
 "lau-banach-agents": "Not numerical functional analysis: Banach-space theory as agent models, teaching-scale.",
 "lau-complex-agents": "Not a complex-analysis CAS: complex analysis and holomorphic dynamics for agents, model-first.",
 "lau-dynamical-algebra": "Not a dynamical-systems solver: the algebra of dynamical systems (operator algebras from evolution).",
 "lau-ensign": "Not an on-call/paging system: the ensign pattern - small models waking on-call to orient from baton and room state.",
 "lau-information-theory": "Not a compression codec (entropy-codec): Shannon entropy, mutual information, channel capacity and source coding at teaching scale.",
 "lau-jepa-gravity": "Not a JEPA implementation: JEPA gravity as room-based values adjusting model parameters, analogy-first.",
 "lau-plato-tutor": "Not a tutoring product: meaning-matched response evaluation in a single embedding space.",
 "lau-port-v2": "Not a port scanner or networking library: async-native port system replacing blocking_lock() deadlock risk, fleet-shaped.",
 "lau-probability-agents": "Not applied statistics: measure-theoretic probability foundations framed for agents.",
 "lau-shell-kernel": "Not an OS kernel: the bare shell kernel, hermes-construct in Rust form.",
 "lau-signal-processing": "Not a DSP production library: filters, transforms, spectral analysis and adaptive filtering for agent telemetry, teaching-scale.",
 # --- catalog slice2 2026-12-27: last outside-role canonicals ---
 "flux-autoscale": "Not a general autoscaler or GPU scheduler: scales FLUX bytecode execution streams up on backpressure and down on idle. Do not use to scale services or containers.",
 "flux-compass": "Not a navigation/geodesy library: heading and orientation with spring-damper physics and cardinal mapping for FLUX agents. Do not use for real-world bearing or distance.",
 "flux-energy": "Not a power/energy management system: ATP-style energy dynamics with circadian modulation modelled for the FLUX VM. Do not use for battery or grid decisions.",
 "flux-ephemeral": "Not a container/VM sandbox: sandboxed task lifecycle with TTL expiry, CPU/memory budgets and output capture in-process. Do not use as a security isolation boundary.",
 "lau-closure": "Not a theorem prover: the closure object / universal Dirac operator framing 14 executable theorems as one spectrum, analogy-first. Do not use to prove new results.",
 "lau-graph-theory": "Not a production graph database or petgraph replacement: graph structures, algorithms and spectral methods at teaching scale. Do not use for large-scale network analysis.",
 "lau-lie-algebra": "Not a CAS: Lie algebra structure constants, representations, exponential map and root systems at teaching scale. Do not use for research-grade symbolic computation.",
 "lau-stochastic-processes": "Not a quantitative-finance library: random walks, martingales, Brownian motion, Markov chains and Ito calculus at teaching scale. Do not use for pricing or risk.",
 "plato-kernel-constraints": "Not a general policy engine: first-person permission filtering with assertive markdown constraints, extracted from plato-kernel. Do not use for multi-tenant authorization.",
 "plato-threshold": "Not a general statistics thresholding tool: adaptive threshold calculation for PLATO deadband filters only. Do not use for signal detection outside that loop.",
 "plato-tile-priority": "Not a general priority queue (std BinaryHeap): deadband P0/P1/P2 tile queue with urgency scoring and drain-by-level. Do not use for arbitrary task scheduling.",
 "plato-trust-beacon": "Not a PKI or attestation system: BeaconLayer adapter for trust event emission, observation and consensus among PLATO agents. Do not use as a root of trust.",
 "quilt-cli-cell": "Not a general CLI framework: the quilt command itself (init/add/graph/tick/gc/save/load/publish/playground). Do not embed it as a library for other tools.",
 "quilt-codegen": "Not a general code generator: generates source from quilt cells (.qzt to source) only. Do not use for non-quilt codegen.",
 "quilt-gc": "Not a language runtime GC: 3-phase garbage collection primitive for quilt cells only. Do not use to manage arbitrary heap objects.",
 "quilt-server-cell": "Not a general web framework (use axum): HTTP server where endpoints are quilt cells. Do not use for non-quilt HTTP services.",
 "quilt-wasm-cell": "Not a general WASM runtime: WebAssembly bindings for quilt cells in the browser. Do not use to run arbitrary WASM modules.",
 "flux-census": "Not a survey/census system or inferential statistics package: population statistics (mean/median/percentiles/outliers/trend) over a slice you supply. Do not use for sampling inference.",
 "flux-dream-cycle": "Not a general job scheduler or cron: priority task scheduling with recurrence, retry and deadlines for FLUX agents, in-process. Do not use for durable distributed scheduling.",
 "lau-differential-topology": "Not a CAS or mesh-topology tool: numerical differential topology on R^n (forms, flows, degree, Euler characteristic) at teaching scale.",
 "lau-symplectic-topology": "Not a symplectic integrator (use symplectic-opt): symplectic topology objects (capacities, Lagrangians, moment maps, Floer homology) at teaching scale.",
 "lau-tropical-geometry": "Not algebraic geometry over a field: max-plus tropical polynomials, Newton polygons and tropical curve skeletons. Do not use for classical variety computations.",
 "plato-tile-batch": "Not tile storage or search: bulk Q/A tile validation, dedup, ID assignment and accept/reject partition over a batch. Do not use for single-tile lifecycle (plato-tile-core).",
 "plato-tile-cascade": "Not a general DAG scheduler: tile dependency graph with BFS invalidation cascade, Kahn sort and cycle detection for PLATO tiles only.",
 "plato-tile-encoder": "Not a general serialization format (use serde): dependency-free codecs for one Q/A tile shape (compact JSON, fixed 384-byte binary, base64). Do not use for arbitrary structs.",
}

PLACEHOLDER = [
    re.compile(r"^[\w-]+ - SuperInstance ecosystem crate\.?$", re.I),
    re.compile(r"^PLATO cognitive architecture component\.?$", re.I),
    re.compile(r"^Rust crate\.?$", re.I),
    re.compile(r"polyformalism canary", re.I),
]
STOP = set("a an the and or of for in on with to from by is are as at into via rust crate library zero deps pure deterministic implementation".split())

def http_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "superinstance-parts/0.1 (+https://github.com/SuperInstance/superinstance)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def fetch_crates(cache, offline):
    if cache and os.path.exists(cache) and (offline or os.environ.get("PARTS_USE_CACHE")):
        return json.load(open(cache))
    user = http_json(f"https://crates.io/api/v1/users/{OWNER_LOGIN}")["user"]
    crates, page = [], 1
    while True:
        d = http_json(f"https://crates.io/api/v1/crates?user_id={user['id']}&per_page=100&page={page}")
        crates += d["crates"]
        if not d["meta"].get("next_page"):
            break
        page += 1
        time.sleep(1.1)  # crates.io polite rate
    if cache:
        json.dump(crates, open(cache, "w"))
    return crates

def fetch_github(cache, offline, no_github):
    """Repo metadata via gh (authenticated on fleet boxes); {} if unavailable."""
    if cache and os.path.exists(cache) and (offline or os.environ.get("PARTS_USE_CACHE")):
        return json.load(open(cache))
    if no_github:
        return {}
    try:
        out = subprocess.run(
            ["gh", "repo", "list", OWNER_LOGIN, "--limit", "6000",
             "--json", "name,description,isArchived,pushedAt,url"],
            capture_output=True, text=True, timeout=600)
        if out.returncode != 0:
            print(f"warn: gh repo list failed: {out.stderr[:200]}", file=sys.stderr)
            return {}
        repos = {r["name"].lower(): r for r in json.loads(out.stdout)}
    except Exception as e:
        print(f"warn: github metadata unavailable: {e}", file=sys.stderr)
        return {}
    if cache:
        json.dump(repos, open(cache, "w"))
    return repos

def fetch_extra(name, gh_repos):
    """GitHub-only part: Cargo.toml description via gh api, else repo metadata."""
    desc, version = "", "0.1.0"
    try:
        out = subprocess.run(["gh", "api", f"repos/{OWNER_LOGIN}/{name}/contents/Cargo.toml", "--jq", ".content"],
                             capture_output=True, text=True, timeout=60)
        if out.returncode == 0:
            import base64
            toml = base64.b64decode(out.stdout).decode("utf-8", "replace")
            m = re.search(r'^description\s*=\s*"([^"]+)"', toml, re.M)
            if m: desc = m.group(1)
            m = re.search(r'^version\s*=\s*"([^"]+)"', toml, re.M)
            if m: version = m.group(1)
    except Exception:
        pass
    meta = gh_repos.get(name.lower(), {})
    return {"id": name, "description": desc or meta.get("description") or EXTRA_DESC.get(name, ""),
            "default_version": version, "downloads": 0, "num_versions": 0,
            "repository": f"https://github.com/{OWNER_LOGIN}/{name}",
            "documentation": None, "updated_at": meta.get("pushedAt", ""),
            "_src": "github", "_archived": bool(meta.get("isArchived"))}

def toks(s):
    return set(t for t in re.findall(r"[a-z0-9]+", (s or "").lower()) if t not in STOP and len(t) > 2)

def placeholder(desc):
    return not desc or any(p.search(desc.strip()) for p in PLACEHOLDER)

def repo_slug(c):
    m = re.match(r"https?://github\.com/([^/]+)/([^/#]+)", c.get("repository") or "")
    return f"{m.group(1)}/{m.group(2).removesuffix('.git')}" if m else None

def score(c):
    v = (c.get("default_version") or "0.0").split(".")
    minor = int(v[1]) if len(v) > 1 and v[1].isdigit() else 0
    major = int(v[0]) if v and v[0].isdigit() else 0
    return (math.log1p(c.get("downloads") or 0) + 1.5 * math.log1p(c.get("num_versions") or 0)
            + (2 if c.get("repository") else 0) + (1 if c.get("documentation") else 0)
            + min(len(c.get("description") or "") / 80, 2) + major * 3 + minor)

# Conservative domain lexicon: keyword -> (in, out). Only from name/description.
LEXICON = [
    (r"graph|laplacian|spectral|sheaf|topolog", "graph", "measure+cert"),
    (r"signal|audio|midi|music|prosody|fourier|wave", "signal", "features"),
    (r"agent|plato|fleet|swarm|consensus|gossip", "agent state", "decision"),
    (r"constraint|conservation|invariant|certificate|certif", "state", "verdict/cert"),
    (r"statistic|bayes|probab|inference|e-value|e-process|testing", "observations", "verdict/interval"),
    (r"geometry|hull|spatial|mesh|splat|collision", "points", "structure"),
    (r"protocol|wire|codec|serial|format|parser", "bytes", "messages"),
    (r"cell|quilt|spreadsheet|tile", "cells", "cells"),
    (r"crypto|hash|sign|merkle|key", "bytes", "proof"),
    (r"learn|train|neural|embedding|model", "data", "prediction"),
    (r"sensor|telemetry|monitor|detect", "stream", "state"),
    (r"marine|boat|vessel|tide|harbor|navigation", "vessel data", "estimate"),
]

def infer(c):
    desc = (c.get("description") or "").strip()
    if placeholder(desc) or len(desc) < 25:
        return "unknown", "unknown", "unknown", "unknown"
    role = re.split(r"[:;—–]|\.\s| - ", desc)[0].strip()
    role = " ".join(role.split()[:5]).rstrip(",")
    hay = (c["id"] + " " + desc).lower()
    inn = out = "per-docs"
    for pat, i, o in LEXICON:
        if re.search(pat, hay):
            inn, out = i, o
            break
    if re.search(r"zero[- ]dep|no[- ]std|dependency-free", hay):
        alloc = "zero-dep?"
    elif re.search(r"streaming|iterator|lazy", hay):
        alloc = "streaming?"
    else:
        alloc = "unknown"
    return role, inn, out, alloc

def cluster_duplicates(crates):
    """Return {loser_id: winner_id} for strong duplicates only.
    Siblings (forge-code/forge-image, quilt-zin/zout) are NOT duplicates:
    they differ in the distinguishing name token. Placeholder descriptions
    never cluster. Same-repo + similar name/description is a duplicate
    publish (plato-core vs si-plato-core)."""
    for c in crates:
        c["_dt"] = set() if placeholder(c.get("description")) else toks(c.get("description"))
        c["_nt"] = set(re.split(r"[-_]", c["id"]))
        c["_score"] = score(c)
    idx = collections.defaultdict(list)
    for i, c in enumerate(crates):
        for t in c["_dt"] | c["_nt"]:
            idx[t].append(i)
    pairs = set()
    for lst in idx.values():
        if len(lst) <= 60:
            pairs.update(itertools.combinations(sorted(lst), 2))
    losers = {}
    for a, b in sorted(pairs):
        A, B = crates[a], crates[b]
        stem0 = lambda s: re.sub(r"-(v\d+|rs|core)$", "", s)
        if stem0(A["id"]) == stem0(B["id"]) and A["id"] != B["id"] and (re.search(r"-v\d+$", A["id"]) or re.search(r"-v\d+$", B["id"])):
            va = int(re.search(r"-v(\d+)$", A["id"]).group(1)) if re.search(r"-v\d+$", A["id"]) else 0
            vb = int(re.search(r"-v(\d+)$", B["id"]).group(1)) if re.search(r"-v\d+$", B["id"]) else 0
            winner, loser = (A, B) if va >= vb else (B, A)
            losers.setdefault(loser["id"], winner["id"])
            continue
        if not A["_dt"] or not B["_dt"]:
            continue
        dj = len(A["_dt"] & B["_dt"]) / max(1, len(A["_dt"] | B["_dt"]))
        nj = len(A["_nt"] & B["_nt"]) / max(1, len(A["_nt"] | B["_nt"]))
        same_repo = repo_slug(A) and repo_slug(A) == repo_slug(B)
        stem = lambda s: re.sub(r"-(v\d+|rs|core)$", "", s)
        strong = (dj >= 0.85 and nj >= 0.5) or (same_repo and dj >= 0.6 and nj >= 0.4) \
            or (stem(A["id"]) == stem(B["id"]) and A["id"] != B["id"])
        if not strong:
            continue
        # -vN wins over unversioned stem; else higher maturity score wins.
        def rank(c):
            m = re.search(r"-v(\d+)$", c["id"])
            return (int(m.group(1)) if m else 0, c["_score"])
        winner, loser = (A, B) if rank(A) >= rank(B) else (B, A)
        if loser["id"] not in losers:
            losers[loser["id"]] = winner["id"]
    return losers

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="PARTS.jsonl")
    ap.add_argument("--crates-cache", default=".parts-crates-cache.json")
    ap.add_argument("--github-cache", default=".parts-github-cache.json")
    ap.add_argument("--maturity", default="maturity.json")
    ap.add_argument("--offline-cache", action="store_true", help="use caches only")
    ap.add_argument("--no-github", action="store_true")
    args = ap.parse_args()

    crates = fetch_crates(args.crates_cache, args.offline_cache)
    gh = fetch_github(args.github_cache, args.offline_cache, args.no_github)
    ids = {c["id"] for c in crates}
    for name in EXTRA_REPOS:
        if name not in ids:
            crates.append(fetch_extra(name, gh))
    # GitHub archived flag for crates whose repo we know.
    for c in crates:
        slug = repo_slug(c)
        if slug and slug.split("/")[0].lower() == OWNER_LOGIN.lower():
            meta = gh.get(slug.split("/")[1].lower())
            if meta:
                c["_archived"] = bool(meta.get("isArchived"))
    losers = cluster_duplicates(crates)
    for k in list(losers):  # resolve chains to ultimate winner
        seen = set()
        while losers[k] in losers and losers[k] not in seen:
            seen.add(k); losers[k] = losers[losers[k]]
    maturity = {}
    if args.maturity and os.path.exists(args.maturity):
        maturity = json.load(open(args.maturity)).get("results", {})

    lines, counts = [], collections.Counter()
    for c in sorted(crates, key=lambda x: x["id"]):
        desc = (c.get("description") or "").strip()
        role, inn, out, alloc = infer(c)
        manual = MANUAL.get(c["id"])
        if manual:
            replaces, status = manual
        elif c["id"] in losers:
            replaces, status = losers[c["id"]], "deprecated"
        elif c.get("_archived") or re.search(r"\bdeprecated\b", desc, re.I):
            replaces, status = None, "deprecated"
        elif placeholder(desc) or len(desc) < 25 or not c.get("repository"):
            replaces, status = None, "experimental"
        elif (c.get("num_versions") or 0) >= 2 or score(c) >= 9:
            replaces, status = None, "canonical"
        else:
            replaces, status = None, "experimental"
        if c["id"] in WHEN_NOT:
            not_use = WHEN_NOT[c["id"]]
        elif status == "deprecated" and replaces:
            not_use = f"dup:use-{replaces}. Do not pick this duplicate; use {replaces} instead."
        elif placeholder(desc):
            not_use = "placeholder-desc:inspect-first"
        elif status == "experimental":
            not_use = "unstamped:inspect-first"
        elif c.get("_src") == "github":
            not_use = "unpublished:git-only"
        else:
            not_use = "outside-role"
        ready = bool(maturity.get(c["id"], {}).get("ready_for_agent")) and status != "deprecated"
        entry = {"id": c["id"], "role": role, "in": inn, "out": out, "alloc": alloc,
                 "status": status, "replaces": replaces, "when_NOT_to_use": not_use,
                 "ready_for_agent": ready}
        slug = repo_slug(c)
        if slug and slug.lower() != f"{OWNER_LOGIN}/{c['id']}".lower():
            entry["repo"] = slug
        if c.get("_src"):
            entry["src"] = c["_src"]
        lines.append(entry)
        counts[status] += 1
    with open(args.out, "w") as f:
        for e in lines:
            f.write(json.dumps(e, separators=(",", ":"), ensure_ascii=True) + "\n")
    chars = [len(json.dumps(e, separators=(",", ":"))) for e in lines]
    print(f"parts={len(lines)} canonical={counts['canonical']} experimental={counts['experimental']} "
          f"deprecated={counts['deprecated']} ready_for_agent={sum(e['ready_for_agent'] for e in lines)}")
    print(f"chars/line mean={sum(chars)/len(chars):.0f} max={max(chars)} approx_tokens/line={sum(chars)/len(chars)/4:.0f}")
    print("duplicate losers:", json.dumps(losers, sort_keys=True))

if __name__ == "__main__":
    main()
