# All our Rust crates

690 crates, each one read in full, in December 2026. Many began as sketches, some with grand names. This page says plainly what each one does, and whether to use it.

**Start here:**

| Crate | For |
|---|---|
| [`constraint-theory-core`](https://crates.io/crates/constraint-theory-core) | Exact directions, whole-number control arithmetic, and golden cells on the sphere. |
| [`first-bits`](https://crates.io/crates/first-bits) | Exact nearest vectors, fast, by reading the first bits first. |
| [`by-bearing`](https://crates.io/crates/by-bearing) | How far away something is, from its direction alone. |
| [`fair-shake`](https://crates.io/crates/fair-shake) | Fair shuffles and weighted picks that others can check afterwards. |
| [`qthe`](https://crates.io/crates/qthe) | Votes that can say "not known yet", with a bound on the doubt. |
| [`undisguise`](https://crates.io/crates/undisguise) | Whether two neural networks are the same one in disguise. |
| [`dodecet-encoder`](https://crates.io/crates/dodecet-encoder) | 12-bit angles, three-phase motor currents and sensor words, in exact whole numbers. |
| [`ternary-types`](https://crates.io/crates/ternary-types) | Balanced ternary digits and numbers. The reference for the other ternary crates. |
| [`flux-isa-std`](https://crates.io/crates/flux-isa-std) | The full FLUX machine. |

**What the last column means**

| | Crates | |
|---|---|---|
| **good** | 145 | Read or repaired, tested, and that version is on crates.io |
| wait for *version* | 302 | Repaired on GitHub, not on crates.io yet. The one there now has faults |
| has known faults | 76 | Do not use yet |
| use *another* | 54 | Another crate does the same, better |
| not kept up | 112 | A sketch or a demo. It stays for those who use it |
| withdrawn | 1 | Do not use |

"Good" means that we found no fault, or repaired those we found. It does not mean that nobody will. Written by a script on 2026-12-26; versions as on crates.io that day.

## Exact geometry and constraints

| Crate | What it does | Use it? |
|---|---|---|
| [`conservation-checker`](https://crates.io/crates/conservation-checker) 0.2.1 | Watches budgets, energy and other amounts that must not fall. | **good** |
| [`conservation-composer`](https://crates.io/crates/conservation-composer) 0.1.0 | Anneals a random-mutation search over chord sequences to lower a cost built from voice-leading distance, a path-graph eigen gap and pitch entropy. | **good** |
| [`conservation-sheaf-flow`](https://crates.io/crates/conservation-sheaf-flow) 0.2.0 | Builds a block graph Laplacian with one matrix per edge, runs explicit diffusion and estimates eigenvalues by inverse iteration. | **good** |
| [`constraint-crdt`](https://crates.io/crates/constraint-crdt) 0.6.0 | Shared data that merges the same way in any order. | **good** |
| [`constraint-theory-core`](https://crates.io/crates/constraint-theory-core) 0.3.1 | Exact directions, whole-number control arithmetic, and golden cells on the sphere. | **good** |
| [`ct-berggren`](https://crates.io/crates/ct-berggren) 0.1.0 | Builds the Berggren tree of primitive Pythagorean triples up to a hypotenuse bound. | **good** |
| [`conservation-law`](https://crates.io/crates/conservation-law) 0.1.2 | Named lists of numbers checked against a stated total, plus flux sums and variance-based invariant search. | wait for 0.2.0 |
| [`conservation-lint`](https://crates.io/crates/conservation-lint) 0.1.0 | Regex scan for numeric constants named *_TOTAL/_SUM/_WEIGHT, '// N tests' comments and small float arrays. | wait for 0.2.0 |
| [`conservation-protocol`](https://crates.io/crates/conservation-protocol) 0.1.0 | Agents exchange their own rows of a graph Laplacian and call it consensus when the second eigenvalue of the partial local matrix passes a threshold. | wait for 0.2.0 |
| [`conservation-spectral-core`](https://crates.io/crates/conservation-spectral-core) 0.1.0 | Builds a weighted graph Laplacian, eigendecomposes it with nalgebra and reports variance-of-differences ratios, z-score outliers and fingerprints. | wait for 0.2.0 |
| [`conservation-verify`](https://crates.io/crates/conservation-verify) 0.1.1 | Runs a user simulation at several sizes and applies threshold checks to the returned metrics. | wait for 0.2.0 |
| [`constraint-audio`](https://crates.io/crates/constraint-audio) 0.1.0 | Offline oscillators, RBJ biquads, ADSR and five presets rendering to f64 buffers. | wait for 0.2.0 |
| [`constraint-dynamics`](https://crates.io/crates/constraint-dynamics) 0.1.0 | Typed constraints over named numeric variables with AC-3, greedy and annealing search, and simple pattern detectors. | wait for 0.2.0 |
| [`constraint-hamiltonian`](https://crates.io/crates/constraint-hamiltonian) 0.1.0 | Finite-difference Euler and Verlet integration of particles with constraint projection and MIDI export. | wait for 0.2.0 |
| [`constraint-mux`](https://crates.io/crates/constraint-mux) 0.2.0 | Reads a serial port and fans bytes out to WebSocket clients, scoring frequencies by distance on a 5-limit just-intonation lattice. | wait for 0.3.0 |
| [`constraint-schedule`](https://crates.io/crates/constraint-schedule) 0.1.0 | Backtracking assignment of tasks to agents on a time grid, plus simulated annealing over the result. | wait for 0.2.0 |
| [`cuda-assembler`](https://crates.io/crates/cuda-assembler) 0.1.1 | Two-pass text assembler to a byte format. | wait for 0.2.0 |
| [`cuda-energy`](https://crates.io/crates/cuda-energy) 0.1.1 | Per-agent energy counters, a cosine day curve and a shared pool. | wait for 0.2.0 |
| [`cuda-instruction-set`](https://crates.io/crates/cuda-instruction-set) 0.1.0 | Opcode enum with a byte encoder, decoder, label-to-jump assembler and a small message codec. | wait for 0.2.0 |
| [`conservation-enforcer-rs`](https://crates.io/crates/conservation-enforcer-rs) 0.1.0 | Runs a fixed FLUX policy program and passes the LLM text through if it stays under a cycle budget. | has known faults |
| [`conservation-regime`](https://crates.io/crates/conservation-regime) 0.1.0 | Computes lambda2/lambda_max of graph snapshots, segments the series and fits an AR(1) forecast. | has known faults |
| [`constraint-theory`](https://crates.io/crates/constraint-theory) 0.1.0 | Generates Pythagorean triples by Euclid's formula and returns the one whose angle is nearest a query. | has known faults |
| [`constraint-theory-nn`](https://crates.io/crates/constraint-theory-nn) 0.1.0 | Binary search over primitive Pythagorean triple angles. | has known faults |
| [`ct-core-ext`](https://crates.io/crates/ct-core-ext) 0.1.0 | A k/c tolerance band and a list of threshold checks. | has known faults |
| [`ct-demo`](https://crates.io/crates/ct-demo) 0.3.0 | Snaps a float to the nearest Pythagorean hypotenuse by binary search over a sorted list. | has known faults |
| [`ct-farey`](https://crates.io/crates/ct-farey) 0.1.0 | Builds the Farey sequence F_n and reports its largest gap. | has known faults |
| [`ct-geometry`](https://crates.io/crates/ct-geometry) 0.1.0 | Nearest-neighbour graph and angular cells for triple points on the circle. | has known faults |
| [`ct-warp`](https://crates.io/crates/ct-warp) 0.1.0 | CPU search and reduce helpers named after GPU warp operations. | has known faults |
| [`conservation-spectral-topology`](https://crates.io/crates/conservation-spectral-topology) 0.1.0 | Power-iteration eigendecomposition of a graph Laplacian with Betti numbers, a cut ratio, a hash fingerprint and a z-score tracker. | use `conservation-spectral-core` |
| [`constraint-theory-metrics`](https://crates.io/crates/constraint-theory-metrics) 0.1.0 | Histogram spread of angles, agreement between two snap closures, and a timing loop. | use `ct-bench` |
| [`ct-bench`](https://crates.io/crates/ct-bench) 0.1.0 | Times and cross-checks triple snapping by binary and brute-force search. | use `constraint-theory-nn` |
| [`ct-holonomy`](https://crates.io/crates/ct-holonomy) 0.1.0 | Random walk that snaps an angle to the nearest triple and sums the snap errors. | use `constraint-theory` |
| [`ct-simd`](https://crates.io/crates/ct-simd) 0.1.0 | Sorted-angle binary search for the nearest triple, run over many queries with Rayon. | use `constraint-theory` |
| [`ct-sternbrocot`](https://crates.io/crates/ct-sternbrocot) 0.1.0 | Euclid-generated triples searched by binary search on angle; a separate mediant walk approximates tan(theta). | use `constraint-theory` |
| [`conservation-compiler`](https://crates.io/crates/conservation-compiler) 0.1.0 | Applies ternary ops to an i8 vector and rejects a step whose sum changes by more than the vector length. | not kept up |
| [`conservation-matrix`](https://crates.io/crates/conservation-matrix) 0.1.0 | Averages of ternary action fractions, fitness history and species counts, with constants from one experiment hard-coded. | not kept up |
| [`constraint-theory-core-cuda`](https://crates.io/crates/constraint-theory-core-cuda) 0.1.0 | Rust extern declarations and wrappers for a CUDA C library that is not in the package. | not kept up |
| [`constraint-theory-demo`](https://crates.io/crates/constraint-theory-demo) 0.5.1 | Rounds numbers to an integer grid and reports a made-up advantage of sqrt(ops). | not kept up |
| [`constraint-theory-llvm`](https://crates.io/crates/constraint-theory-llvm) 0.1.1 | Writes a text LLVM IR template from a solver trace, hand-writes x86 bytes into a heap buffer, and simulates a quadratic Bezier spline. | not kept up |
| [`ct-cuda-prep`](https://crates.io/crates/ct-cuda-prep) 0.1.0 | CPU snap that sorts all triples on every call, plus fixed estimate constants. | not kept up |
| [`ct-learned`](https://crates.io/crates/ct-learned) 0.1.0 | Piecewise-linear guess of an index in a sorted angle list, then a scan of +/- epsilon entries. | not kept up |
| [`ct-proofs`](https://crates.io/crates/ct-proofs) 0.1.0 | Loops that test Pythagorean identities over generated triples and print PASS or FAIL. | not kept up |
| [`cuda-biology`](https://crates.io/crates/cuda-biology) 0.1.0 | An energy budget, pattern-matched gene selection and substring blocklist for a toy agent. | not kept up |
| [`cuda-forth`](https://crates.io/crates/cuda-forth) 0.1.0 | A small stack interpreter for integer Forth words. | not kept up |
| [`cuda-neurotransmitter`](https://crates.io/crates/cuda-neurotransmitter) 0.1.0 | Decaying typed signal intensities with thresholds, synapse weights and fixed cascades. | not kept up |

## FLUX: a small machine for constraints

| Crate | What it does | Use it? |
|---|---|---|
| [`flux-algebra`](https://crates.io/crates/flux-algebra) 0.2.0 | Modular pitch arithmetic, P/L/R triad moves, min-plus helpers and a tuning table. | **good** |
| [`flux-isa`](https://crates.io/crates/flux-isa) 0.1.2 | The FLUX instruction set (first version). | **good** |
| [`flux-isa-edge`](https://crates.io/crates/flux-isa-edge) 0.4.0 | FLUX programs for sensors, with a small local server. | **good** |
| [`flux-isa-mini`](https://crates.io/crates/flux-isa-mini) 0.2.0 | The FLUX machine for the smallest chips, without std. | **good** |
| [`flux-isa-std`](https://crates.io/crates/flux-isa-std) 0.3.0 | The full FLUX machine. | **good** |
| [`flux-isa-thor`](https://crates.io/crates/flux-isa-thor) 0.2.0 | An HTTP server around a float stack VM, a CPU backtracking solver and sonar formulas; GPU, compile and verify parts are stubs. | **good** |
| [`flux-ast`](https://crates.io/crates/flux-ast) 0.1.1 | Enum and struct definitions for constraint trees with three tree queries. | wait for 0.2.0 |
| [`flux-confidence`](https://crates.io/crates/flux-confidence) 0.1.0 | A scalar confidence with linear blend, linear decay and harmonic-style combinations. | wait for 0.2.0 |
| [`flux-ffi`](https://crates.io/crates/flux-ffi) 0.1.0 | Nine one-line C functions: norm, edge count, sums, clamped linear interpolation and deadband. | wait for 0.2.0 |
| [`flux-fracture`](https://crates.io/crates/flux-fracture) 0.1.0 | Connected components of a constraint/variable bipartite graph, plus bitwise OR of masks. | wait for 0.2.0 |
| [`flux-hdc`](https://crates.io/crates/flux-hdc) 0.1.0 | 1024-bit hypervectors with XOR binding, majority bundling, rotation and nearest-concept lookup. | wait for 0.2.0 |
| [`flux-index`](https://crates.io/crates/flux-index) 0.1.0 | In-memory inverted index with TF-IDF cosine ranking. | wait for 0.2.0 |
| [`flux-keeper`](https://crates.io/crates/flux-keeper) 0.1.0 | Records ok/failure reports per check id, counts consecutive failures and emits timeout strings on tick. | wait for 0.2.0 |
| [`flux-lucid`](https://crates.io/crates/flux-lucid) 0.1.7 | Intent vectors of nine numbers with distance checks, integer range checks at several widths, and 12-step headings; re-exports two other crates. | wait for 0.4.0 |
| [`flux-perception`](https://crates.io/crates/flux-perception) 0.1.0 | Weighted mean of active sensor readings above a confidence threshold, with variance. | wait for 0.2.0 |
| [`flux-policy-tester`](https://crates.io/crates/flux-policy-tester) 0.1.1 | A small 32-bit register VM and assembler with input/output text metrics, test suites and a random-input runner. | wait for 0.2.0 |
| [`flux-registry-cli`](https://crates.io/crates/flux-registry-cli) 0.1.1 | Downloads policy JSON from GitHub and runs its bytecode on a small i32 stack VM. | wait for 0.2.0 |
| [`flux-stigmergy`](https://crates.io/crates/flux-stigmergy) 0.1.0 | A 64x64 grid of pheromone strengths with deposit, decay and gradient. | wait for 0.2.0 |
| [`flux-telepathy`](https://crates.io/crates/flux-telepathy) 0.1.0 | An in-memory outbox and inbox of messages. | wait for 0.2.0 |
| [`flux-trust`](https://crates.io/crates/flux-trust) 0.1.0 | Keeps one f64 score per agent id, blended as old*(1-w)+evidence*w and multiplied down on decay. | wait for 0.2.0 |
| [`flux-vm-v3`](https://crates.io/crates/flux-vm-v3) 0.1.0 | Stack VM with range checks, a hash chain of results, and a Rust f64 range checker labelled JIT. | wait for 0.2.0 |
| [`flux-contracts`](https://crates.io/crates/flux-contracts) 0.1.0 | Shared data types and two traits, with an XOR parity byte over JSON. | has known faults |
| [`flux-provenance`](https://crates.io/crates/flux-provenance) 0.1.1 | An HTTP service that stores submitted traces in sled and hashes them into Merkle trees. | has known faults |
| [`flux-social`](https://crates.io/crates/flux-social) 0.1.0 | A directed weighted edge list with BFS path and in-weight sum. | has known faults |
| [`flux-tensor-midi`](https://crates.io/crates/flux-tensor-midi) 0.1.1 | A nine-value i8 vector with distances, smoothing clocks, ratio snapping, MIDI event wrappers and chord naming over channel indices. | has known faults |
| [`flux-vm`](https://crates.io/crates/flux-vm) 0.2.0 | A u8 stack machine with about 42 opcodes, gas, and a 32-deep call stack. | has known faults |
| [`flux-vm-tests`](https://crates.io/crates/flux-vm-tests) 0.1.0 | A table of 15 bytecode programs with expected stack tops; its own test runs them on flux-vm. | use `flux-vm` |
| [`flux-bridge`](https://crates.io/crates/flux-bridge) 0.1.1 | An opcode walker that returns Pass unless it hits GUARD_TRAP, or ASSERT while register 0 low byte is zero. | not kept up |
| [`flux-importer`](https://crates.io/crates/flux-importer) 0.1.0 | Decodes nine byte opcodes into an in-memory MIR-like struct. | not kept up |
| [`flux-verify-api`](https://crates.io/crates/flux-verify-api) 0.1.2 | An HTTP service that regex-scrapes numbers from a sentence and applies a comparison, a range check or a fixed-constant sonar equation. | not kept up |

## Fleets of agents

| Crate | What it does | Use it? |
|---|---|---|
| [`fleet-config`](https://crates.io/crates/fleet-config) 0.1.0 | Deserializes a host list from JSON and rejects empty names or IPs. | **good** |
| [`fleet-bottle`](https://crates.io/crates/fleet-bottle) 0.1.0 | A typed message envelope with JSON and framed encoding and an in-memory queue. | wait for 0.2.0 |
| [`fleet-build`](https://crates.io/crates/fleet-build) 0.1.0 | A CLI that runs cargo test over repos, commits with git add -A and pushes, deletes target dirs and applies regex-based code edits. | wait for 0.2.0 |
| [`fleet-conservation`](https://crates.io/crates/fleet-conservation) 0.1.0 | Sums token/time/tool counts and code-change counts, scales each into a capped weighted score and compares their sum with 1. | wait for 0.2.0 |
| [`fleet-coordinate`](https://crates.io/crates/fleet-coordinate) 0.1.0 | Counts edges against 2V-3, compares direction dot products between neighbours, snaps a 2D vector to a fixed table and computes fixed beam formulas. | wait for 0.2.0 |
| [`fleet-coordinator`](https://crates.io/crates/fleet-coordinator) 0.1.0 | An in-memory node table that assigns tasks to the least loaded node with matching tags. | wait for 0.2.0 |
| [`fleet-dedup`](https://crates.io/crates/fleet-dedup) 0.1.0 | CLI that hashes source files per git repo, compares a 256-bit summary of counts and hashes, and writes an archive plan. | wait for 0.2.0 |
| [`fleet-ensemble`](https://crates.io/crates/fleet-ensemble) 0.1.0 | Orders agents' MIDI note proposals by role, removes duplicates, filters by range/key and appends them to a tick-stamped list. | wait for 0.2.0 |
| [`fleet-i2i-protocol`](https://crates.io/crates/fleet-i2i-protocol) 0.1.0 | A text header format for agent messages with an in-memory unicast, group and broadcast transport and a handler dispatch. | wait for 0.2.0 |
| [`fleet-math-c`](https://crates.io/crates/fleet-math-c) 0.1.0 | C-callable Eisenstein norm and lattice snap, 2V-3 edge count, i64 product check, L1 distance and 48-sector angle quantiser. | wait for 0.2.0 |
| [`fleet-midi-harmonizer`](https://crates.io/crates/fleet-midi-harmonizer) 0.1.0 | Maps the sign of a ternary vector sum to diatonic chords, voices them in four parts and scores rule violations. | wait for 0.2.0 |
| [`fleet-midi-pulse`](https://crates.io/crates/fleet-midi-pulse) 0.1.0 | A tick counter with bar and beat positions, tempo point interpolation, channel broadcast and a drift-correcting interval. | wait for 0.2.0 |
| [`fleet-topology`](https://crates.io/crates/fleet-topology) 0.1.0 | A node/edge list with BFS paths, a cycle enumerator and a parity count of flagged edges per cycle. | wait for 0.2.0 |
| [`fleet-warden`](https://crates.io/crates/fleet-warden) 0.1.0 | Measures and deletes target directories, caches, other Rust toolchains, old sessions and HuggingFace files under the home directory. | wait for 0.2.0 |
| [`fleet-bridge`](https://crates.io/crates/fleet-bridge) 0.1.0 | A demo binary that looks up an adapter by source name and returns a canned ok reply without sending anything. | not kept up |
| [`fleet-conductor`](https://crates.io/crates/fleet-conductor) 0.1.0 | A stub with one hello() function. | not kept up |
| [`fleet-event-router`](https://crates.io/crates/fleet-event-router) 0.1.0 | A demo binary that picks a target by substring match on three hardcoded events. | not kept up |

## Mathematics and agents (`lau-`)

| Crate | What it does | Use it? |
|---|---|---|
| [`lau-a2ui-protocol`](https://crates.io/crates/lau-a2ui-protocol) 0.1.0 | UI-state structs with a small versioned, CRC32-checked binary packet framing over bincode. | **good** |
| [`lau-agent-dream`](https://crates.io/crates/lau-agent-dream) 0.1.0 | Clusters text memories by word/tag overlap and emits concatenated, shuffled or replayed strings with fixed scores. | **good** |
| [`lau-ensign`](https://crates.io/crates/lau-ensign) 0.1.1 | State machine for an on-call helper: deadband thresholds, trend label, event-log narrative and counters. | **good** |
| [`lau-ensign-sdk`](https://crates.io/crates/lau-ensign-sdk) 0.1.0 | Profile builder, validation, seven persona presets and a registry that assigns profiles to rooms; no model is called. | **good** |
| [`lau-graph-theory`](https://crates.io/crates/lau-graph-theory) 0.1.0 | Traversal, shortest paths, spanning trees, max flow, matching, connectivity, betweenness and Laplacian spectra. | **good** |
| [`lau-gravity-field`](https://crates.io/crates/lau-gravity-field) 0.1.0 | Three-component vectors per room, relaxed along weighted connections, with energy and history statistics. | **good** |
| [`lau-kintsugi-runtime`](https://crates.io/crates/lau-kintsugi-runtime) 0.1.0 | Records breaks and repairs per artifact, adding a caller-supplied value for each repair. | **good** |
| [`lau-plato-room-sdk`](https://crates.io/crates/lau-plato-room-sdk) 0.1.0 | Builder and validator for room manifests with wiki pages, help files and named callback controls. | **good** |
| [`lau-ricci-flow-agents`](https://crates.io/crates/lau-ricci-flow-agents) 0.1.0 | Ollivier-Ricci curvature via min-cost-flow W1, Forman curvature and a discrete Ricci flow on weighted graphs; a genuine small implementation. | **good** |
| [`lau-a2a-protocol`](https://crates.io/crates/lau-a2a-protocol) 0.1.0 | In-memory agent cards, HMAC-signed message structs, topic/capability lookup; no transport. | wait for 0.2.0 |
| [`lau-affordance`](https://crates.io/crates/lau-affordance) 0.1.0 | A rule list that blocks actions over budget or needing approval/crew, plus XP and usage-weight trees. | wait for 0.2.0 |
| [`lau-agent-homeostasis`](https://crates.io/crates/lau-agent-homeostasis) 0.1.0 | Setpoint and tolerance table with PID, bang-bang and zone regulators, alerts and a sine-wave setpoint. | wait for 0.2.0 |
| [`lau-agent-thermodynamics`](https://crates.io/crates/lau-agent-thermodynamics) 0.1.0 | Evaluates Landauer, Carnot, Szilard, Jarzynski and constant-metric thermodynamic-length formulas with agent wording. | wait for 0.2.0 |
| [`lau-algebraic-geometry`](https://crates.io/crates/lau-algebraic-geometry) 0.1.0 | Implements multivariate polynomials with f64 coefficients, a Buchberger Groebner basis, and grid-search root finding. | wait for 0.2.0 |
| [`lau-algebraic-topology`](https://crates.io/crates/lau-algebraic-topology) 0.1.0 | Real simplicial homology via Smith normal form over i64, plus hand-entered tables of homotopy groups and duality. | wait for 0.2.0 |
| [`lau-approximation-theory`](https://crates.io/crates/lau-approximation-theory) 0.1.0 | Real Lagrange/Newton interpolation, cubic splines, least squares, Chebyshev, Pade, a partial Remez and Fourier fits. | wait for 0.2.0 |
| [`lau-async-tick`](https://crates.io/crates/lau-async-tick) 0.1.0 | Synchronous priority-queue drain with registered handlers; no async anywhere. | wait for 0.2.0 |
| [`lau-banach-agents`](https://crates.io/crates/lau-banach-agents) 0.1.0 | Small finite-dimensional linear algebra (norms, contraction iteration, functionals) under functional-analysis names. | wait for 0.2.0 |
| [`lau-category-theory`](https://crates.io/crates/lau-category-theory) 0.1.0 | Stores finite categories, functors and natural transformations as name-keyed tables and checks some of their laws where entries exist. | wait for 0.2.0 |
| [`lau-chaos-theory`](https://crates.io/crates/lau-chaos-theory) 0.1.0 | RK4 integrators for standard attractors, escape-time fractals, box-counting dimensions, Lyapunov exponents and symbolic entropy. | wait for 0.2.0 |
| [`lau-complex-agents`](https://crates.io/crates/lau-complex-agents) 0.1.0 | Finite-difference and quadrature complex analysis, Mobius maps, Julia/Mandelbrot iteration and potential theory. | wait for 0.2.0 |
| [`lau-conservation-laws`](https://crates.io/crates/lau-conservation-laws) 0.1.0 | Upwind finite volume in 1-D, sum-of-charge bookkeeping, a quadratic-form 'Noether charge' and a log-union CRDT. | wait for 0.2.0 |
| [`lau-construct-cli`](https://crates.io/crates/lau-construct-cli) 0.1.0 | Text dashboard rendering and an in-memory deployment list. | wait for 0.2.0 |
| [`lau-control-theory-agents`](https://crates.io/crates/lau-control-theory-agents) 0.1.0 | State-space, LQR/LQG, transfer functions, PID, pole placement and H-infinity on nalgebra. | wait for 0.2.0 |
| [`lau-dg-algebra`](https://crates.io/crates/lau-dg-algebra) 0.1.0 | Finite-dimensional graded matrices with rank-based cohomology and exterior-algebra tables; higher structures are stubs. | wait for 0.2.0 |
| [`lau-diffusion-agents`](https://crates.io/crates/lau-diffusion-agents) 0.1.0 | Finite-difference PDE solvers, random-walk and Langevin samplers, graph diffusion and 1D transport. | wait for 0.2.0 |
| [`lau-dynamical-algebra`](https://crates.io/crates/lau-dynamical-algebra) 0.1.0 | Transfer/Koopman/Ruelle matrices, subshift counting, entropy, Lyapunov spectra and zeta determinants on finite matrices. | wait for 0.2.0 |
| [`lau-electromagnetism`](https://crates.io/crates/lau-electromagnetism) 0.1.0 | Evaluates textbook closed-form electrostatics, magnetostatics, plane-wave, circuit-element and Boris-pusher formulas, plus a toy agents-as-charges simulation. | wait for 0.2.0 |
| [`lau-evolutionary-computation`](https://crates.io/crates/lau-evolutionary-computation) 0.1.0 | Working GA, differential evolution, tree GP operators and an NSGA-II loop over f64 genomes. | wait for 0.2.0 |
| [`lau-free-probability-agents`](https://crates.io/crates/lau-free-probability-agents) 0.1.0 | Computes free cumulants by enumerating non-crossing partitions, semicircle and Marchenko-Pastur formulas, and adds cumulants for free sums. | wait for 0.2.0 |
| [`lau-game-theory-agents`](https://crates.io/crates/lau-game-theory-agents) 0.1.0 | Support-enumeration Nash, VCG, auctions, Shapley, core, bargaining, replicator and extensive-form backward induction. | wait for 0.2.0 |
| [`lau-harmonic-analysis`](https://crates.io/crates/lau-harmonic-analysis) 0.1.0 | DFT/radix-2 FFT, Fourier series, windows, periodogram/Welch, Haar wavelet, numerical Laplace and Z. | wait for 0.2.0 |
| [`lau-hodge-theory`](https://crates.io/crates/lau-hodge-theory) 0.1.0 | Signed incidence matrices on constant forms in n variables, with a star, Laplacian and SVD split. | wait for 0.2.0 |
| [`lau-information-geometry`](https://crates.io/crates/lau-information-geometry) 0.1.0 | Exponential-family formulas, small dense linear algebra, Fisher information and natural gradient for 1D distributions. | wait for 0.2.0 |
| [`lau-information-geometry-agents`](https://crates.io/crates/lau-information-geometry-agents) 0.1.0 | Gives densities, scores and Fisher matrices for a few exponential families, natural-gradient steps, and placeholder connections and curvature. | wait for 0.2.0 |
| [`lau-information-theory`](https://crates.io/crates/lau-information-theory) 0.1.0 | Entropy, divergences, mutual information, Blahut-Arimoto capacity, Huffman codes and simple rate-distortion formulas. | wait for 0.2.0 |
| [`lau-inheritance`](https://crates.io/crates/lau-inheritance) 0.1.0 | Registry of makers and artifacts with generation counts, condition decay and notes. | wait for 0.2.0 |
| [`lau-jepa-gravity`](https://crates.io/crates/lau-jepa-gravity) 0.1.1 | Keyword-scores the style of a message, keeps a per-room moving average in [-1,1] and maps it to preset LLM parameters. | wait for 0.2.0 |
| [`lau-lie-algebra`](https://crates.io/crates/lau-lie-algebra) 0.1.0 | Lie algebras by structure constants with Jacobi, solvability, Killing form, representations, truncated BCH and root systems. | wait for 0.2.0 |
| [`lau-matrix-analysis`](https://crates.io/crates/lau-matrix-analysis) 0.1.0 | nalgebra-based dense decompositions, matrix functions, norms and structured matrices; a real but uneven small library. | wait for 0.2.0 |
| [`lau-measure-agents`](https://crates.io/crates/lau-measure-agents) 0.1.0 | Measure theory on finite string sets: power-set sigma-algebras, table-lookup measures, finite sums as integrals. | wait for 0.2.0 |
| [`lau-morse-theory`](https://crates.io/crates/lau-morse-theory) 0.1.0 | Bookkeeping over a hand-typed list of critical points (index, value): counts, Morse inequalities, toy handle/persistence/Reeb constructions. | wait for 0.2.0 |
| [`lau-network-science`](https://crates.io/crates/lau-network-science) 0.1.0 | Basic undirected graph models, centralities, Louvain-style communities, SIR/SIS simulation and percolation. | wait for 0.2.0 |
| [`lau-optimal-transport-agents`](https://crates.io/crates/lau-optimal-transport-agents) 0.1.0 | 1D discrete optimal transport: W1/W2/Wp by CDF and quantile, log-domain Sinkhorn, monotone maps, quantile-average barycenters. | wait for 0.2.0 |
| [`lau-penrose-growth`](https://crates.io/crates/lau-penrose-growth) 0.1.1 | Golden-ratio, Fibonacci-substitution and logarithmic-spiral arithmetic, plus a stack of rhomb records that is not a tiling. | wait for 0.2.0 |
| [`lau-plato-tutor`](https://crates.io/crates/lau-plato-tutor) 0.1.1 | Quiz runner scoring answers by exact variants, keyword substrings and features such as length and punctuation. | wait for 0.2.0 |
| [`lau-port`](https://crates.io/crates/lau-port) 0.1.0 | Synchronous port trait with memory, stdout and append-to-file implementations and a registry. | wait for 0.2.0 |
| [`lau-port-v2`](https://crates.io/crates/lau-port-v2) 0.1.0 | Async message ports over tokio mpsc channels: paired, broadcast, multiplexed and buffered. | wait for 0.2.0 |
| [`lau-probability-theory`](https://crates.io/crates/lau-probability-theory) 0.1.0 | Common distributions, conjugate updates, z/t/chi-squared tests, copulas and a Metropolis sampler. | wait for 0.2.0 |
| [`lau-quantum-topology`](https://crates.io/crates/lau-quantum-topology) 0.1.0 | Stores Fibonacci and Ising anyon data, standard gate matrices, braid words with Burau matrices, and a Burau-determinant expression labelled Jones polynomial. | wait for 0.2.0 |
| [`lau-quipu`](https://crates.io/crates/lau-quipu) 0.1.0 | Tree of cords holding base-10 digit knots for numbers. | wait for 0.2.0 |
| [`lau-resolvent-leverage`](https://crates.io/crates/lau-resolvent-leverage) 0.1.0 | Treats any matrix as symmetric and reports eigenvalue gap, kernel projector, resolvent norm and a Taylor-series exp(-tL). | wait for 0.2.0 |
| [`lau-room-acoustics`](https://crates.io/crates/lau-room-acoustics) 0.1.0 | Rectangular-room modes, Sabine reverberation, Schroeder frequency, first reflections and a DFT. | wait for 0.2.0 |
| [`lau-room-native`](https://crates.io/crates/lau-room-native) 0.1.3 | A room struct with canned controls, help text and specialist names, plus beam in/out, a handover note and an energy counter. | wait for 0.2.0 |
| [`lau-sheaf-cohomology`](https://crates.io/crates/lau-sheaf-cohomology) 0.1.0 | A real cellular sheaf cohomology over small complexes: coboundary, Laplacians, kernel ranks and eigenvalues. | wait for 0.2.0 |
| [`lau-sheaf-spectrum`](https://crates.io/crates/lau-sheaf-spectrum) 0.1.0 | Dense sheaf Laplacian on graphs with eigendecomposition, kernel projection, Euler diffusion and H0 barcodes. | wait for 0.2.0 |
| [`lau-shell-kernel`](https://crates.io/crates/lau-shell-kernel) 0.1.0 | File-backed registry of tiles, ports, allowances and child shells with JSON persistence. | wait for 0.2.0 |
| [`lau-shell-lifecycle`](https://crates.io/crates/lau-shell-lifecycle) 0.1.0 | A state machine for process records plus a registry and use-strength counters; it launches nothing. | wait for 0.2.0 |
| [`lau-shell-transport`](https://crates.io/crates/lau-shell-transport) 0.1.1 | Passes JSON envelopes between processes through JSONL files with flock, length-prefixed streams, or in-memory queues, with a router by shell id. | wait for 0.2.0 |
| [`lau-signal-processing`](https://crates.io/crates/lau-signal-processing) 0.1.0 | FFT, convolution, FIR and IIR filtering, LMS and RLS, STFT and Levinson-Durbin. | wait for 0.2.0 |
| [`lau-spectral-graph-agent`](https://crates.io/crates/lau-spectral-graph-agent) 0.1.0 | Jacobi eigensolver on graph Laplacians with spectral clustering, Cheeger constant, heat wavelets, PageRank and sparsification. | wait for 0.2.0 |
| [`lau-stochastic-geometry`](https://crates.io/crates/lau-stochastic-geometry) 0.1.0 | Poisson sampling, Boolean model, Ripley K/L, Delaunay, Voronoi clipping, Matern fields and grid percolation. | wait for 0.2.0 |
| [`lau-supergeometry`](https://crates.io/crates/lau-supergeometry) 0.1.0 | Supermatrix algebra with Berezinian, bitmask exterior algebra, Berezin integration and toy graded scalars. | wait for 0.2.0 |
| [`lau-symplectic-topology`](https://crates.io/crates/lau-symplectic-topology) 0.1.0 | Standard symplectic form checks, closed-form capacity formulas, table lookups and small Z2 chain homology. | wait for 0.2.0 |
| [`lau-tick-runtime`](https://crates.io/crates/lau-tick-runtime) 0.1.0 | Runs registered handlers in priority order each tick under an energy budget and keeps history. | wait for 0.2.0 |
| [`lau-tropical-geometry`](https://crates.io/crates/lau-tropical-geometry) 0.1.0 | Max-plus polynomials, 2D Newton polygons, and tropical curve vertices from triple intersections. | wait for 0.2.0 |
| [`lau-vibe-field`](https://crates.io/crates/lau-vibe-field) 0.1.0 | A 2-D grid of f64 with deposit/withdraw, a five-point diffusion step, gradients and advection, all on the CPU. | wait for 0.2.0 |
| [`lau-agent-shell`](https://crates.io/crates/lau-agent-shell) 0.1.0 | Small state machine mapping readings and predictions to a game character appearance. | has known faults |
| [`lau-conservation-engine`](https://crates.io/crates/lau-conservation-engine) 0.1.0 | Per-agent energy accounts with transfers, a history log and a check of total balance against gamma+h+c-alpha ln(entropy). | has known faults |
| [`lau-conservation-guard`](https://crates.io/crates/lau-conservation-guard) 0.1.0 | A spend/refund ledger against a fixed budget with per-room and per-model totals. | has known faults |
| [`lau-intention`](https://crates.io/crates/lau-intention) 0.1.0 | A task dependency graph with budgets and capability-matching assignment, built from keyword templates. | has known faults |
| [`lau-memory-tiles`](https://crates.io/crates/lau-memory-tiles) 0.1.0 | An in-memory tagged record store with importance decay, substring/metadata clustering and a small link graph. | has known faults |
| [`lau-a2ui`](https://crates.io/crates/lau-a2ui) 0.1.0 | Defines a world/agent/room state struct, diffs agents and rooms, and prints it as JSON, text, HTML or SSML. | use `lau-a2ui-protocol` |
| [`lau-agent-unify`](https://crates.io/crates/lau-agent-unify) 0.1.0 | Enums, a HashMap registry and a connection list for agents. | use `lau-a2a-protocol` |
| [`lau-free-probability`](https://crates.io/crates/lau-free-probability) 0.1.0 | Non-crossing partition moment-cumulant conversion (real) plus laws, convolutions and entropy. | use `lau-free-probability-agents` |
| [`lau-adinkra`](https://crates.io/crates/lau-adinkra) 0.1.0 | Turns five 0-1 trait scores into a symbol record by threshold rules and clusters agents by distance. | not kept up |
| [`lau-agent-organism`](https://crates.io/crates/lau-agent-organism) 0.1.0 | Glues an identity-matrix LQR, Kalman update, gradient step, energy counter and a hand-written list of 14 "theorems" into one step loop. | not kept up |
| [`lau-agent-runtime`](https://crates.io/crates/lau-agent-runtime) 0.1.0 | A small stack-machine interpreter with an energy budget and line-based assembler. | not kept up |
| [`lau-categorical-homotopy`](https://crates.io/crates/lau-categorical-homotopy) 0.1.0 | Piecewise-linear number sequences on [0,1], graph connectivity and cycle checks, and hand-labelled type levels. | not kept up |
| [`lau-categorical-mechanics`](https://crates.io/crates/lau-categorical-mechanics) 0.1.0 | Block and product operations on small matrices with agent labels, plus a symplectic matrix check. | not kept up |
| [`lau-closure`](https://crates.io/crates/lau-closure) 0.1.0 | Hand-written tridiagonal matrices labelled with theorem names, their eigenvalues, a block-diagonal stack and normalized spectrum distances. | not kept up |
| [`lau-construct-integration-v2`](https://crates.io/crates/lau-construct-integration-v2) 0.1.0 | Private mock types plus tests of those mocks; no real Wave 8-11 crate is a dependency. | not kept up |
| [`lau-contact-agents`](https://crates.io/crates/lau-contact-agents) 0.1.0 | Vectors and matrices for the standard contact form and Reeb field, with hard-coded answers for the advanced parts. | not kept up |
| [`lau-derived-topos`](https://crates.io/crates/lau-derived-topos) 0.1.0 | Small finite categories given by tables, Gaussian-elimination ranks of a chain complex, and two-valued boolean logic. | not kept up |
| [`lau-glue`](https://crates.io/crates/lau-glue) 0.1.0 | Registries and toy numerics meant to connect other maths crates: type and theorem matching, spectra, a Kalman step, a graph and a 'topos' checklist. | not kept up |
| [`lau-grand-unification`](https://crates.io/crates/lau-grand-unification) 0.1.0 | Builds small complex matrices and returns booleans, most from tautologies, under fourteen theorem names; also a hard-coded list of crate names. | not kept up |
| [`lau-kahler-agents`](https://crates.io/crates/lau-kahler-agents) 0.1.0 | Standard J, metric and symplectic block matrices on C^n, fixed Hodge diamonds and stubbed curvature. | not kept up |
| [`lau-kahler-geometry`](https://crates.io/crates/lau-kahler-geometry) 0.1.0 | Hermitian matrices, the associated 2-form, and constant CP^n tables; all differential geometry is stubbed. | not kept up |
| [`lau-leverage-singularity`](https://crates.io/crates/lau-leverage-singularity) 0.1.0 | Vector distances, inverse-square weights, spirals and byte entropy, dressed with constant zero-work and infinite-influence methods. | not kept up |
| [`lau-probability-agents`](https://crates.io/crates/lau-probability-agents) 0.1.0 | lib.rs is the cargo new template, so the module files shipped in src/ are never built or tested. | not kept up |
| [`lau-self-modeling`](https://crates.io/crates/lau-self-modeling) 0.1.0 | A fixed nine-step toy update loop on a float vector with running statistics, a homeostat and fixed-point iteration. | not kept up |
| [`lau-sia2-engine`](https://crates.io/crates/lau-sia2-engine) 0.1.0 | Keeps a history of named scores and reports distance ratios, a fixed matrix eigendecomposition and templated prompt text. | not kept up |
| [`lau-singular-spde`](https://crates.io/crates/lau-singular-spde) 0.1.0 | 1D finite-difference Euler-Maruyama heat equation with polynomial terms, Hermite polynomials and hard-coded agent-type tables. | not kept up |

## Plato: rooms and tiles for agents

| Crate | What it does | Use it? |
|---|---|---|
| [`plato-alert`](https://crates.io/crates/plato-alert) 0.1.0 | Alert structs with severity, route filtering, acknowledge and escalate. | **good** |
| [`plato-distill`](https://crates.io/crates/plato-distill) 0.2.0 | Logs distillation records and computes edit distance, KL divergence, softmax and loss trends. | **good** |
| [`plato-flux-opcodes`](https://crates.io/crates/plato-flux-opcodes) 0.1.0 | Defines 16 one-byte tile opcodes with encode and decode; a user gets a tiny bytecode format with no interpreter. | **good** |
| [`plato-health`](https://crates.io/crates/plato-health) 0.1.0 | Classifies a room from error count and response time and aggregates check records. | **good** |
| [`plato-i2i`](https://crates.io/crates/plato-i2i) 0.1.1 | Builds, parses and validates a small message struct and picks the most trusted agent. | **good** |
| [`plato-lab-guard`](https://crates.io/crates/plato-lab-guard) 0.3.0 | Records hypotheses, applies string checks to the claim, and scores 1 - comprehension*generalization*retention against a threshold. | **good** |
| [`plato-room`](https://crates.io/crates/plato-room) 0.2.0 | Loads markdown tiles with dependencies and runs a Jacobi eigensolver on their adjacency matrix. | **good** |
| [`plato-room-nav`](https://crates.io/crates/plato-room-nav) 0.1.0 | A room graph with Dijkstra shortest route, breadth-first reachability, bookmarks and dead-end lists. | **good** |
| [`plato-threshold`](https://crates.io/crates/plato-threshold) 0.1.0 | Computes an acceptance band from history by mean, moving average or smoothing plus standard deviations, or by percentiles. | **good** |
| [`plato-tile-current`](https://crates.io/crates/plato-tile-current) 0.2.0 | Exports and imports tiles as tab-separated lines. | **good** |
| [`plato-tile-fountain`](https://crates.io/crates/plato-tile-fountain) 0.1.0 | Pulls question-answer pairs from text by line patterns such as ' is ', headings, Q/A and doc comments. | **good** |
| [`plato-tile-graph`](https://crates.io/crates/plato-tile-graph) 0.1.0 | A string-keyed dependency graph with cycle check, topological sort and reachability. | **good** |
| [`plato-tile-metrics`](https://crates.io/crates/plato-tile-metrics) 0.1.0 | Counts tiles by domain, source and confidence bucket and tracks growth. | **good** |
| [`plato-tile-ranker`](https://crates.io/crates/plato-tile-ranker) 0.1.0 | Weighted sum of six tile signals with a keyword cutoff and a bonus for high priority levels. | **good** |
| [`plato-tile-search`](https://crates.io/crates/plato-tile-search) 0.1.1 | Ranks in-memory tiles by substring keyword hits, trigram Jaccard, word Jaccard and domain match. | **good** |
| [`plato-afterlife`](https://crates.io/crates/plato-afterlife) 0.2.0 | Stores strings from departed agents with a weight starting at 0.1 that shrinks each tick and grows when a substring query matches. | wait for 0.3.0 |
| [`plato-audio-jepa`](https://crates.io/crates/plato-audio-jepa) 0.1.0 | Computes the first 16 DFT bins, centroid, band energy, onset rate and peak tempo. | wait for 0.2.0 |
| [`plato-constraints`](https://crates.io/crates/plato-constraints) 0.1.0 | Runs user-supplied checker closures in dependency order and totals pass, fail and a weighted score. | wait for 0.2.0 |
| [`plato-core`](https://crates.io/crates/plato-core) 0.1.0 | Room state with sensors, actuators, alarms and history, and a parser and formatter for a line protocol; usable as the model behind a small device server. | wait for 0.2.0 |
| [`plato-deploy-policy`](https://crates.io/crates/plato-deploy-policy) 0.1.0 | Maps the geometric mean of confidence, trust and relevance to Live, Monitored or HumanGated, with a rollout ledger. | wait for 0.2.0 |
| [`plato-engine-block`](https://crates.io/crates/plato-engine-block) 0.1.0 | A sensor/actuator registry with alarm rules, a ring buffer of ticks, a text command handler and an optional TCP server. | wait for 0.2.0 |
| [`plato-filter`](https://crates.io/crates/plato-filter) 0.1.0 | Moving-average, exponential, median, Savitzky-Golay, scalar Kalman, Butterworth and notch filters, derivative and integral over slices. | wait for 0.2.0 |
| [`plato-fleet-graph`](https://crates.io/crates/plato-fleet-graph) 0.1.0 | In-memory directed graph with BFS paths, Dijkstra, connected components and PageRank; the path and component parts are usable. | wait for 0.2.0 |
| [`plato-ghostable`](https://crates.io/crates/plato-ghostable) 0.1.0 | Keeps a health number per tile that falls with time and moves tiles between alive, fading, ghost and resurrected states. | wait for 0.2.0 |
| [`plato-kernel`](https://crates.io/crates/plato-kernel) 0.2.0 | A binary that bundles keyword tile scoring, substring safety checks, a git wrapper, an in-memory event bus and a TCP text protocol. | wait for 0.3.0 |
| [`plato-kernel-constraints`](https://crates.io/crates/plato-kernel-constraints) 0.1.0 | Returns a fixed three-rule matrix for any identity and checks a command's first word against it; also matches markdown "must/never" bullets by two-word substrings. | wait for 0.2.0 |
| [`plato-midi-bridge`](https://crates.io/crates/plato-midi-bridge) 0.1.0 | Argmax/clock-interval helpers, a 5D-to-2D cut-and-project, and cosine similarity on 109-value vectors. | wait for 0.2.0 |
| [`plato-mythos-bridge`](https://crates.io/crates/plato-mythos-bridge) 0.1.0 | Named after cultural traditions: a digit-tree number codec, exponential-decay event memory, averaging consensus, weighted shortest path, series similarity scores and a health score. | wait for 0.2.0 |
| [`plato-nervous`](https://crates.io/crates/plato-nervous) 0.1.0 | Threshold and drift filters with an optional boundary heuristic, an Ollama client, and a linear next-state predictor. | wait for 0.2.0 |
| [`plato-predict`](https://crates.io/crates/plato-predict) 0.1.0 | Naive, moving-average, exponential-smoothing and line-fit forecasts, z-score anomalies and error measures on a value series. | wait for 0.2.0 |
| [`plato-relay`](https://crates.io/crates/plato-relay) 0.2.0 | Breadth-first search for a fewest-hop path over an in-memory trust graph, charging the sender energy and raising trust on used edges. | wait for 0.3.0 |
| [`plato-room-context`](https://crates.io/crates/plato-room-context) 0.1.0 | A token-budgeted list of context entries with several eviction policies. | wait for 0.2.0 |
| [`plato-room-search`](https://crates.io/crates/plato-room-search) 0.1.0 | BM25 keyword search with one-edit fuzzy matching over in-memory documents; usable for small collections. | wait for 0.2.0 |
| [`plato-runtime-kernel`](https://crates.io/crates/plato-runtime-kernel) 0.1.0 | Room JSON records, keyword checks on text, and line-by-line diff, patch and merge. | wait for 0.2.0 |
| [`plato-semantic-sim`](https://crates.io/crates/plato-semantic-sim) 0.1.0 | Compares caller-supplied vectors (cosine, dot, distances, Jaccard) with top-k and k-means; usable as a tiny brute-force vector store. | wait for 0.2.0 |
| [`plato-temporal-validity`](https://crates.io/crates/plato-temporal-validity) 0.1.0 | Ages records through valid, grace and expired states with a decaying score; usable freshness logic. | wait for 0.2.0 |
| [`plato-ternary-bridge`](https://crates.io/crates/plato-ternary-bridge) 0.1.0 | Turns sensor readings into -1/0/+1 by thresholds, packs them into a u32, takes majority votes and delta or run-length compresses histories. | wait for 0.2.0 |
| [`plato-tile-batch`](https://crates.io/crates/plato-tile-batch) 0.1.0 | Validates lengths and confidence over a slice of tiles, partitions, deduplicates exactly and summarises. | wait for 0.2.0 |
| [`plato-tile-cache`](https://crates.io/crates/plato-tile-cache) 0.1.0 | An LRU map with tick-based TTL and hit counters. | wait for 0.1.1 |
| [`plato-tile-dedup`](https://crates.io/crates/plato-tile-dedup) 2.0.0 | Scores two questions by exact match, keyword Jaccard, cosine of 32-bucket byte-trigram counts and question type, and flags a merge at 0.85. | wait for 2.1.0 |
| [`plato-tile-encoder`](https://crates.io/crates/plato-tile-encoder) 0.1.0 | Encodes a tile record as hand-written JSON, a 384-byte record or base64 and back. | wait for 0.2.0 |
| [`plato-tile-priority`](https://crates.io/crates/plato-tile-priority) 0.1.0 | A three-level FIFO queue with urgency that holds back P2 while P0 is pending. | wait for 0.2.0 |
| [`plato-tile-query`](https://crates.io/crates/plato-tile-query) 0.1.0 | Builds a description of a query (filters, sort, page) and offers a small cache keyed on it; it never runs a query on any tile. | wait for 0.2.0 |
| [`plato-tile-room-bridge`](https://crates.io/crates/plato-tile-room-bridge) 0.1.0 | Keeps tiles in a store and lists them per room with capacity limits. | wait for 0.2.0 |
| [`plato-tile-scorer`](https://crates.io/crates/plato-tile-scorer) 2.0.0 | Weighted sum of eight supplied signals with a keyword gate and priority boosts. | wait for 2.1.0 |
| [`plato-tile-split`](https://crates.io/crates/plato-tile-split) 0.1.0 | Splits long text into chunks under a token estimate at headings and code fences, with character overlap. | wait for 0.2.0 |
| [`plato-tile-validate`](https://crates.io/crates/plato-tile-validate) 0.1.0 | Averages six checks (confidence, length, age, usage, domain, word similarity) and accepts at 0.6. | wait for 0.2.0 |
| [`plato-timing`](https://crates.io/crates/plato-timing) 0.1.0 | A beat counter whose tempo moves toward a preset for each energy level, with countdown events. | wait for 0.2.0 |
| [`plato-training-casino`](https://crates.io/crates/plato-training-casino) 0.1.0 | A multi-armed bandit with five selection strategies; as written its reward estimate and two strategies are wrong. | wait for 0.2.0 |
| [`plato-trust-beacon`](https://crates.io/crates/plato-trust-beacon) 0.1.0 | Stores trust events per target and averages their signed strengths into a 0-1 score. | wait for 0.2.0 |
| [`plato-config`](https://crates.io/crates/plato-config) 0.1.0 | A config struct with defaults, environment overrides, range validation and merge. | has known faults |
| [`plato-dashboard`](https://crates.io/crates/plato-dashboard) 0.1.0 | Renders room, fleet and alarm panels with sparklines into a string. | has known faults |
| [`plato-deadband`](https://crates.io/crates/plato-deadband) 0.1.1 | Blocks an action containing a learned substring and passes it only if it substring-matches a registered channel. | has known faults |
| [`plato-dynamic-locks`](https://crates.io/crates/plato-dynamic-locks) 0.1.0 | Stores trigger strings with a trust-weighted strength and returns those that substring-match an input in either direction. | has known faults |
| [`plato-eval`](https://crates.io/crates/plato-eval) 0.1.0 | Scores question-answer records by answer length, field presence and stated confidence, then lists weak ones and per-domain averages. | has known faults |
| [`plato-instinct`](https://crates.io/crates/plato-instinct) 0.2.0 | Turns energy, threat, trust, capacity and idle count into a list of named reflexes sorted by urgency using fixed thresholds. | has known faults |
| [`plato-matrix-bridge`](https://crates.io/crates/plato-matrix-bridge) 0.1.0 | Converts tile, constraint and heartbeat structs to and from Matrix custom events and, with a feature, posts them to a homeserver. | has known faults |
| [`plato-mud`](https://crates.io/crates/plato-mud) 0.1.0 | A text-adventure engine with rooms, tiles, NPCs and crafting, played on stdin. | has known faults |
| [`plato-room-scheduler`](https://crates.io/crates/plato-room-scheduler) 0.1.0 | Ranks rooms by tile-count bands and picks jobs greedily within a concurrency and minutes budget. | has known faults |
| [`plato-sentiment-vocab`](https://crates.io/crates/plato-sentiment-vocab) 0.1.0 | Suggests fixed words when any of six 0-1 readings is above 0.65 or below 0.35. | has known faults |
| [`plato-sim-bridge`](https://crates.io/crates/plato-sim-bridge) 0.1.0 | Turns a caller-supplied list of events and sentiment snapshots into pattern strings and tiles. | has known faults |
| [`plato-tile-import`](https://crates.io/crates/plato-tile-import) 0.1.0 | Parses question/answer tiles from Markdown, a hand-written JSON reader, CSV and plain paragraphs, and writes Markdown and others. | has known faults |
| [`plato-tile-pipeline`](https://crates.io/crates/plato-tile-pipeline) 0.1.0 | Same code as plato-tile-api: length and confidence checks, word-overlap score plus constants, sorted list and summary. | has known faults |
| [`plato-tile-prompt`](https://crates.io/crates/plato-tile-prompt) 0.1.0 | Sorts tiles by priority and score, concatenates those that fit a four-characters-per-token budget, and appends warnings and the query. | has known faults |
| [`plato-tile-store`](https://crates.io/crates/plato-tile-store) 2.0.0 | In-memory lists of tile versions with rollback, dependency edges and invalidation that lowers dependents' confidence. | has known faults |
| [`plato-tile-version`](https://crates.io/crates/plato-tile-version) 0.1.0 | Keeps an in-memory version tree of one tile's text with named branches, line-set diff and rollback. | has known faults |
| [`plato-address-bridge`](https://crates.io/crates/plato-address-bridge) 0.1.0 | A HashMap of named rooms with exits, buildable from a colon-separated 'dir>room' chain. | use `plato-room-nav` |
| [`plato-e2e-pipeline-v2`](https://crates.io/crates/plato-e2e-pipeline-v2) 0.1.0 | Gates tiles on length, confidence and age, scores by word overlap, stores versions and flags near-identical ones. | use `plato-tile-pipeline` |
| [`plato-embed`](https://crates.io/crates/plato-embed) 0.1.0 | Pads or truncates a list of numbers (or hashes a string) into a vector, then does brute-force cosine search and greedy threshold clustering. | use `plato-tile-dedup` |
| [`plato-genepool-tile`](https://crates.io/crates/plato-genepool-tile) 0.1.0 | Converts 'gene' records to tiles and back, with a small pool that crosses over the top two and deactivates the weakest quarter. | use `plato-instinct` |
| [`plato-i2i-dcs`](https://crates.io/crates/plato-i2i-dcs) 0.1.0 | Per-agent maps of three belief scores, a substring lock list, a two-pattern command denylist, and a consensus_round that only counts which IDs exist. | use `plato-dynamic-locks` |
| [`plato-prediction`](https://crates.io/crates/plato-prediction) 0.1.0 | Packs a value, confidence and type code into a fixed-length vector and compares such vectors. | use `plato-embed` |
| [`plato-prompt-builder`](https://crates.io/crates/plato-prompt-builder) 0.1.0 | Concatenates highest-scored Q/A pairs within a chars/4 budget and prefixes the query. | use `plato-tile-prompt` |
| [`plato-relay-tidepool`](https://crates.io/crates/plato-relay-tidepool) 0.1.0 | A bounded in-memory queue per agent that pops the message with the highest priority*(0.3+0.7*trust). | use `plato-relay` |
| [`plato-room-engine`](https://crates.io/crates/plato-room-engine) 0.1.0 | A map of rooms with parent links and back/forward history. | use `plato-room-nav` |
| [`plato-sim-channel`](https://crates.io/crates/plato-sim-channel) 0.1.0 | Per-channel bounded queues that can move messages flagged as simulated between channels. | use `plato-relay-tidepool` |
| [`plato-tile-api`](https://crates.io/crates/plato-tile-api) 0.1.0 | Rejects short or low-confidence question/answer tiles, scores the rest by word overlap plus fixed constants, and keeps them in a Vec. | use `plato-tile-pipeline` |
| [`plato-tile-cascade`](https://crates.io/crates/plato-tile-cascade) 0.1.0 | Marks tiles depending on a changed tile as invalid, breadth first. | use `plato-tile-graph` |
| [`plato-unified-belief`](https://crates.io/crates/plato-unified-belief) 0.2.0 | Keeps three 0-1 numbers per key, combines them by geometric mean and nudges them with a 4:1 moving average. | use `plato-deploy-policy` |
| [`plato-cli`](https://crates.io/crates/plato-cli) 0.1.0 | A demo CLI searching nine built-in tiles, substring-checking commands and printing a fixed crate graph. | not kept up |
| [`plato-dcs`](https://crates.io/crates/plato-dcs) 0.2.0 | A state machine that splits a tile into ceil(4*complexity) string copies, gives them to the highest-scoring agent, scores them as 5.88*trust or trust, and multiplies the mean by 21.87/5.88. | not kept up |
| [`plato-demo`](https://crates.io/crates/plato-demo) 0.1.0 | A terminal script that calls other PLATO crates and prints banners, counts and scores. | not kept up |
| [`plato-e2e-pipeline`](https://crates.io/crates/plato-e2e-pipeline) 0.1.0 | A self-contained copy of a divide/assign/score state machine whose scores are trust times the constant 5.88, followed by threshold tiering. | not kept up |
| [`plato-forge-pipeline`](https://crates.io/crates/plato-forge-pipeline) 0.1.0 | Copies each input string 43 times with a '[variant:i]' suffix and assigns scores and deploy tiers that rise with i. | not kept up |
| [`plato-inference-runtime`](https://crates.io/crates/plato-inference-runtime) 0.1.0 | Bookkeeping for a queue of requests and loaded-model flags; the caller supplies the closure that stands for inference. | not kept up |
| [`plato-jepa`](https://crates.io/crates/plato-jepa) 0.1.0 | A vector store with distance and clustering helpers and a 'predictor' that is a fixed average of past vectors. | not kept up |
| [`plato-room-persist`](https://crates.io/crates/plato-room-persist) 0.1.0 | An in-memory HashMap with a change log and up to ten in-memory snapshots. | not kept up |
| [`plato-ship-protocol`](https://crates.io/crates/plato-ship-protocol) 0.1.0 | Six traits and a struct that calls them in a fixed order; a user gets interface definitions with no implementations. | not kept up |
| [`plato-vision-jepa`](https://crates.io/crates/plato-vision-jepa) 0.1.0 | Histogram intersection change detector, quadrant averages, mean displacement and a 16-slot struct. | not kept up |

## Quilt

| Crate | What it does | Use it? |
|---|---|---|
| [`quilt-cell`](https://crates.io/crates/quilt-cell) 0.6.2 | A struct bundling an input map, output map and seven small state fields; tick() integrates a position/velocity and records a surprise that compares the input with itself. | **good** |
| [`quilt-rust-vibe`](https://crates.io/crates/quilt-rust-vibe) 0.1.0 | HashMap of 16 i16 dials per id with undirected links, dial-0 propagation, alternating +/-1 tick and FNV-1a hashes. | **good** |
| [`quilt-save`](https://crates.io/crates/quilt-save) 0.6.2 | Writes a list of cells and edges as JSON and reads it back. | **good** |
| [`quilt-topology`](https://crates.io/crates/quilt-topology) 0.6.2 | An edge list plus an E - V + C count over a map of graphs. | **good** |
| [`quilt-adapters`](https://crates.io/crates/quilt-adapters) 0.2.1 | Implements the quilt-core traits over quilt-rust-vibe, the edge CellGraph and a phi-lattice Penrose graph with Laplacian diffusion. | wait for 0.3.0 |
| [`quilt-cycle`](https://crates.io/crates/quilt-cycle) 0.1.0 | Mark-and-sweep over a string graph from roots, also keeping any cell ever viewed. | wait for 0.2.0 |
| [`quilt-link`](https://crates.io/crates/quilt-link) 0.1.0 | Parses .qm lines and checks link targets, duplicate binds (strict) and depends_on cycles. | wait for 0.2.0 |
| [`quilt-state`](https://crates.io/crates/quilt-state) 0.1.0 | JSON and JSONL load/save via a temp file and rename, plus a schema-number check. | wait for 0.1.1 |
| [`quilt-types`](https://crates.io/crates/quilt-types) 0.1.0 | Serde types for the five opcode records with reachability and cycle detection. | wait for 0.1.1 |
| [`quilt-vm`](https://crates.io/crates/quilt-vm) 0.1.0 | A map of named values with links and a queue of closures run on tick. | wait for 0.2.0 |
| [`quilt-vm-wasm`](https://crates.io/crates/quilt-vm-wasm) 0.1.0 | Records binds, links, effect names, views and ticks in memory, with BFS reachability and wasm-bindgen wrappers. | wait for 0.2.0 |
| [`quilt-c`](https://crates.io/crates/quilt-c) 0.1.0 | Compiles a C cell kernel; the Rust side exposes only an opcode name list and FNV-1a. | has known faults |
| [`quilt-core`](https://crates.io/crates/quilt-core) 0.1.0 | Cell and Fabric traits plus an in-memory HashMap reference fabric. | has known faults |
| [`quilt-doubleentry`](https://crates.io/crates/quilt-doubleentry) 0.6.0 | Two floats normalised to sum 1, with a transfer that moves amounts between them. | has known faults |
| [`quilt-opt`](https://crates.io/crates/quilt-opt) 0.1.0 | Adds two-hop composed links, dedups links, joins effect names and drops unused immutable cells. | has known faults |
| [`quilt-vibe`](https://crates.io/crates/quilt-vibe) 0.6.0 | Damped Euler integration of one scalar position. | has known faults |
| [`quilt-error`](https://crates.io/crates/quilt-error) 0.6.0 | An error enum with Display. | not kept up |
| [`quilt-jepa`](https://crates.io/crates/quilt-jepa) 0.6.2 | Euclidean distance between two maps, with a history of the values. | use `quilt-cell` |
| [`quilt-murmur`](https://crates.io/crates/quilt-murmur) 0.6.2 | Two queues and a topic filter; no transport. | use `quilt-cell` |
| [`quilt-watch`](https://crates.io/crates/quilt-watch) 0.6.0 | A 2-D point pulled toward a target with velocity decay. | use `quilt-vibe` |
| [`quilt-zin`](https://crates.io/crates/quilt-zin) 0.6.0 | A HashMap<String,f64> wrapper. | use `quilt-cell` |
| [`quilt-zoo`](https://crates.io/crates/quilt-zoo) 0.6.0 | A static table of 13 cell kind names, icons, colours and sizes. | not kept up |
| [`quilt-zout`](https://crates.io/crates/quilt-zout) 0.6.0 | A HashMap<String,f64> wrapper. | use `quilt-cell` |
| [`quilt-async`](https://crates.io/crates/quilt-async) 0.6.0 | A Future that returns Ready on its third poll. | not kept up |
| [`quilt-bridges`](https://crates.io/crates/quilt-bridges) 0.6.0 | Returns a hard-coded list of 22 names with fixed cell and edge counts. | not kept up |
| [`quilt-canary`](https://crates.io/crates/quilt-canary) 0.1.0 | A binary that prints the FNV-1a 64 hash of a fixed string. | not kept up |
| [`quilt-cli-cell`](https://crates.io/crates/quilt-cli-cell) 0.6.0 | A Project struct holding cells, with tick_all and JSON save/load. | not kept up |
| [`quilt-codegen`](https://crates.io/crates/quilt-codegen) 0.6.0 | String-formats cell ids into Python, Rust and TypeScript constructor lines. | not kept up |
| [`quilt-edge-arch`](https://crates.io/crates/quilt-edge-arch) 0.1.0 | A list of up to 1024 cells with tick counters, a byte ring buffer, a size-threshold dispatch rule and a pointer struct. | not kept up |
| [`quilt-egg`](https://crates.io/crates/quilt-egg) 0.1.0 | A cell with a list of allowed action strings, a weight map and 16 dials summed modulo 4. | not kept up |
| [`quilt-eval`](https://crates.io/crates/quilt-eval) 0.6.0 | Stores formula strings and returns 0.0 for every one. | not kept up |
| [`quilt-fs`](https://crates.io/crates/quilt-fs) 0.6.0 | Wraps paths with read/write/size helpers and lists a directory. | not kept up |
| [`quilt-gc`](https://crates.io/crates/quilt-gc) 0.6.0 | Adds caller-supplied numbers to merged/decayed/pruned counters. | not kept up |
| [`quilt-net`](https://crates.io/crates/quilt-net) 0.6.0 | A vector of in-process peers; broadcast calls each peer gossip locally. | not kept up |
| [`quilt-react`](https://crates.io/crates/quilt-react) 0.6.0 | Stores cells and dependency names; tick_dirty ticks only the cells explicitly marked dirty. | not kept up |
| [`quilt-server-cell`](https://crates.io/crates/quilt-server-cell) 0.6.0 | A HashMap from "METHOD:path" to a fixed response string. | not kept up |
| [`quilt-subleq`](https://crates.io/crates/quilt-subleq) 0.1.0 | A small subleq interpreter, a few 2-3 instruction programs named after opcodes, and a typed-operand subtract over tape and maps. | not kept up |
| [`quilt-time`](https://crates.io/crates/quilt-time) 0.6.0 | A wall-clock millisecond timer with a tick counter. | not kept up |
| [`quilt-timesfm-rust`](https://crates.io/crates/quilt-timesfm-rust) 0.1.0 | Stores up to 512 values and emits a "forecast" from a hash of their bits, clipped to +/-50. | not kept up |
| [`quilt-wasm-cell`](https://crates.io/crates/quilt-wasm-cell) 0.6.0 | A Cell plus a module name string; js_compatible() returns true. | not kept up |

## Ternary: -1, 0 and 1

| Crate | What it does | Use it? |
|---|---|---|
| [`ternary-bayesian`](https://crates.io/crates/ternary-bayesian) 0.2.0 | Holds 3-valued probability distributions with Bayes updates, entropy and KL, plus a heuristic 'network' blend and a toy naive Bayes; the distribution type is usable for small three-outcome updates. | **good** |
| [`ternary-btree`](https://crates.io/crates/ternary-btree) 0.1.2 | A 2-3 style B+ tree map. | **good** |
| [`ternary-channel`](https://crates.io/crates/ternary-channel) 0.2.0 | In-process FIFO, priority and outbox queues for messages. | **good** |
| [`ternary-classifier`](https://crates.io/crates/ternary-classifier) 0.1.0 | Labels an agent's five behaviour rates with one of five fixed species by threshold rules, with k-means, centroid boundaries and permutation importance; usable to bucket bot strategies. | **good** |
| [`ternary-compiler`](https://crates.io/crates/ternary-compiler) 0.1.0 | Turns a +/0/- string into an action table, dropping or filling zeros. | **good** |
| [`ternary-compression`](https://crates.io/crates/ternary-compression) 0.1.1 | Run-length, Huffman, dictionary and 5-trits-per-byte packing. | **good** |
| [`ternary-coordination`](https://crates.io/crates/ternary-coordination) 0.2.0 | Arithmetic, matrices and balanced ternary over the integers mod 3, plus a matrix 'consensus' and small eigenvalue solver; the GF(3) arithmetic is usable. | **good** |
| [`ternary-ear-training`](https://crates.io/crates/ternary-ear-training) 0.1.0 | Quizzes on trit differences and prefix matching against fixed patterns. | **good** |
| [`ternary-entropy`](https://crates.io/crates/ternary-entropy) 0.1.2 | Entropy, mutual information and divergences for 3-outcome distributions. | **good** |
| [`ternary-explain`](https://crates.io/crates/ternary-explain) 0.1.0 | Stores caller-supplied scores and feature contributions and formats them into text, audit log and counterfactual. | **good** |
| [`ternary-fitness`](https://crates.io/crates/ternary-fitness) 0.1.0 | Enumerates all 3^n strategies over an additive per-state reward table and finds local maxima, basins and a Pareto front. | **good** |
| [`ternary-geometry`](https://crates.io/crates/ternary-geometry) 0.1.0 | Distances, Voronoi labels, convex hull and area on the 3x3 and 3x3x3 grid; a user gets small grid helpers. | **good** |
| [`ternary-hash`](https://crates.io/crates/ternary-hash) 0.1.2 | Polynomial, FNV, MinHash, Bloom and banded hashes over i8 trit slices. | **good** |
| [`ternary-lattice`](https://crates.io/crates/ternary-lattice) 0.1.3 | Lattices with ternary coordinates. | **good** |
| [`ternary-matrix`](https://crates.io/crates/ternary-matrix) 0.2.1 | Matrices of -1, 0 and 1. | **good** |
| [`ternary-memory`](https://crates.io/crates/ternary-memory) 0.1.1 | Ring buffer with forgetting curves, running outcome statistics and an episode list. | **good** |
| [`ternary-pid`](https://crates.io/crates/ternary-pid) 0.1.1 | A textbook PID (no time step) whose output is reduced to its sign. | **good** |
| [`ternary-platoon`](https://crates.io/crates/ternary-platoon) 0.1.0 | Places agents on integer grid offsets behind a leader and relays messages along the member list. | **good** |
| [`ternary-priority-queue`](https://crates.io/crates/ternary-priority-queue) 0.1.0 | BinaryHeap ordered by score, priority, then age. | **good** |
| [`ternary-regex`](https://crates.io/crates/ternary-regex) 0.1.0 | Fixed-length trit patterns compiled through NFA and subset construction to a DFA with partition refinement. | **good** |
| [`ternary-room`](https://crates.io/crates/ternary-room) 0.1.0 | Rooms with agent lists, key-value environment, doors and an enter/leave log. | **good** |
| [`ternary-science`](https://crates.io/crates/ternary-science) 0.1.4 | Experiments with ternary values, with their data. | **good** |
| [`ternary-story`](https://crates.io/crates/ternary-story) 0.1.0 | A branching-story engine with three choices per node and a running score; usable for tiny text games. | **good** |
| [`ternary-transform`](https://crates.io/crates/ternary-transform) 0.1.1 | Haar average/difference wavelet, low-frequency DFT features, cosine random features and simple kernels on trit vectors. | **good** |
| [`ternary-trees`](https://crates.io/crates/ternary-trees) 0.1.1 | A decision tree with 3-way splits and a 'random forest'. | **good** |
| [`ternary-types`](https://crates.io/crates/ternary-types) 0.3.2 | Balanced ternary digits and numbers. The reference for the other ternary crates. | **good** |
| [`ternary-validation`](https://crates.io/crates/ternary-validation) 0.1.0 | Runs length, sum, run-length and diversity rules over a trit vector and collects findings. | **good** |
| [`ternary-weather`](https://crates.io/crates/ternary-weather) 0.1.0 | A toroidal cellular automaton of temperature, pressure and horizontal wind trits. | **good** |
| [`ternary-agent`](https://crates.io/crates/ternary-agent) 0.1.0 | Agent struct with a three-state enum, string memory, threshold strategy and pool. | wait for 0.2.0 |
| [`ternary-attention`](https://crates.io/crates/ternary-attention) 0.1.0 | Maps trits to scaled ramp vectors and runs ordinary softmax attention in f64. | wait for 0.2.0 |
| [`ternary-beacon`](https://crates.io/crates/ternary-beacon) 0.1.0 | Presence messages, a range filter, include/exclude criteria and a timed registry. | wait for 0.2.0 |
| [`ternary-causality`](https://crates.io/crates/ternary-causality) 0.1.0 | A DAG with threshold propagation, do() by edge cutting, correlation-based edges and difference of means. | wait for 0.2.0 |
| [`ternary-cell`](https://crates.io/crates/ternary-cell) 0.1.1 | A 3-byte trit cell with dwell/flip counters and population statistics. | wait for 0.2.0 |
| [`ternary-checkpoint`](https://crates.io/crates/ternary-checkpoint) 0.1.0 | Thresholds f32 weights to 2-bit trits with a scale, hashes the packed words and saves with bincode. | wait for 0.2.0 |
| [`ternary-curriculum`](https://crates.io/crates/ternary-curriculum) 0.1.0 | Difficulty schedules and a train-until-threshold loop with attempt limits. | wait for 0.2.0 |
| [`ternary-distributed`](https://crates.io/crates/ternary-distributed) 0.1.0 | In-memory gossip, vector clocks, heartbeat timeout and a simplified vote protocol. | wait for 0.2.0 |
| [`ternary-dockyard`](https://crates.io/crates/ternary-dockyard) 0.1.0 | Moves agent records between two maps and applies fixed health/state heuristics. | wait for 0.2.0 |
| [`ternary-ensemble`](https://crates.io/crates/ternary-ensemble) 0.1.0 | Combines threshold-on-dot-product classifiers over 3 labels by vote, reweighting or a linear meta layer. | wait for 0.2.0 |
| [`ternary-fence`](https://crates.io/crates/ternary-fence) 0.1.0 | A signal/wait flag on Mutex and Condvar with a pool and manager; usable to make one thread wait for another. | wait for 0.1.1 |
| [`ternary-flux`](https://crates.io/crates/ternary-flux) 0.1.0 | Propagates trits through a DAG of lookup-table nodes with signed edges. | wait for 0.2.0 |
| [`ternary-gauge-theory`](https://crates.io/crates/ternary-gauge-theory) 0.1.0 | Runs Metropolis Monte Carlo of a Z3 gauge field on a 2D periodic lattice and measures plaquettes and Wilson loops; usable as a teaching simulator. | wait for 0.2.0 |
| [`ternary-grammar`](https://crates.io/crates/ternary-grammar) 0.1.0 | Tokenizes, parses, generates and evaluates small expressions over {-1,0,+1}; Add saturates (1+1=1). | wait for 0.2.0 |
| [`ternary-graph`](https://crates.io/crates/ternary-graph) 0.1.0 | Adjacency-matrix graph with -1/0/+1 weights: paths, label propagation, modularity, spectral split. | wait for 0.3.0 |
| [`ternary-harbor`](https://crates.io/crates/ternary-harbor) 0.1.0 | Berth bookkeeping: dock, reserve, queue, move, storm list. | wait for 0.2.0 |
| [`ternary-kernel-launch`](https://crates.io/crates/ternary-kernel-launch) 0.1.0 | Computes grid/block sizes and simulates a FIFO stream and events on the CPU. | wait for 0.2.0 |
| [`ternary-mirror`](https://crates.io/crates/ternary-mirror) 0.1.0 | Compares key/version/checksum maps between a primary and replicas in memory. | wait for 0.2.0 |
| [`ternary-mud`](https://crates.io/crates/ternary-mud) 0.1.0 | Room graph with a Dirichlet solver and a "lostness" score. | wait for 0.2.0 |
| [`ternary-muse`](https://crates.io/crates/ternary-muse) 0.1.0 | Generates and mutates trit patterns and scores symmetry, transitions and zero ratio. | wait for 0.2.0 |
| [`ternary-noise`](https://crates.io/crates/ternary-noise) 0.1.0 | Adds pseudo-random noise to trit vectors, measures error rate and SNR, and applies majority/median filters. | wait for 0.2.0 |
| [`ternary-prophet`](https://crates.io/crates/ternary-prophet) 0.1.0 | Linear-trend and autocorrelation forecasts of a trit sequence. | wait for 0.2.0 |
| [`ternary-replay`](https://crates.io/crates/ternary-replay) 0.1.0 | Records trit sequences and regenerates a pseudo-random sequence from a seed. | wait for 0.2.0 |
| [`ternary-retry`](https://crates.io/crates/ternary-retry) 0.1.0 | Outcome counters, shift-based backoff and a circuit breaker. | wait for 0.2.0 |
| [`ternary-scheduling-v2`](https://crates.io/crates/ternary-scheduling-v2) 0.1.0 | Two FIFO queues, named resource counters and least-loaded worker choice. | wait for 0.2.0 |
| [`ternary-search-rs`](https://crates.io/crates/ternary-search-rs) 0.1.0 | HTTP server doing brute-force cosine search over 384-float vectors from a local file. | wait for 0.2.0 |
| [`ternary-semaphore`](https://crates.io/crates/ternary-semaphore) 0.1.0 | A counting semaphore with a waiting queue. | wait for 0.2.0 |
| [`ternary-spreadsheet`](https://crates.io/crates/ternary-spreadsheet) 0.1.0 | A grid of trit cells with a few formulas, mutation fill and fitness sort. | wait for 0.2.0 |
| [`ternary-steganography`](https://crates.io/crates/ternary-steganography) 0.1.0 | Writes bytes or characters into a trit vector, mostly by overwriting it. | wait for 0.2.0 |
| [`ternary-tensor`](https://crates.io/crates/ternary-tensor) 0.1.0 | Dense and sparse trit arrays with clamped add, clamped matmul/contraction and a majority-sign "decomposition". | wait for 0.2.0 |
| [`ternary-tidelight`](https://crates.io/crates/ternary-tidelight) 0.1.0 | Tick counter, phase offsets, day/night windows and a repeat-last predictor. | wait for 0.2.0 |
| [`ternary-transfer`](https://crates.io/crates/ternary-transfer) 0.1.0 | Copies or blends weight vectors and scores them with a fixed linear formula. | wait for 0.2.0 |
| [`ternary-version`](https://crates.io/crates/ternary-version) 0.1.0 | Version vectors over a HashMap with merge. | wait for 0.2.0 |
| [`ternary-wasm`](https://crates.io/crates/ternary-wasm) 0.1.0 | A 6-trit word type, toy agents and a small formula-cell engine with C exports. | wait for 0.2.0 |
| [`ternary-consensus`](https://crates.io/crates/ternary-consensus) 0.1.0 | In-memory vote counting over trits: a 'Raft' that assigns every node the value directly, a two-pass majority, and a voting tally. No messages or failures. | has known faults |
| [`ternary-dynamics`](https://crates.io/crates/ternary-dynamics) 0.1.0 | Records population counts over generations and flags jumps, plateaus and drops with thresholds. | has known faults |
| [`ternary-field`](https://crates.io/crates/ternary-field) 0.1.0 | Forward differences, a 4-neighbour Laplacian and second differences on an i8 grid. | has known faults |
| [`ternary-reef`](https://crates.io/crates/ternary-reef) 0.1.0 | A bookkeeping simulation of polyps, corals, symbionts and zones with energy and health states. | has known faults |
| [`ternary-bloom-filter`](https://crates.io/crates/ternary-bloom-filter) 0.2.1 | A 1024-slot array of -1/0/+1 written by correlated polynomial hashes. | use `ternary-hash` |
| [`ternary-pack`](https://crates.io/crates/ternary-pack) 0.1.0 | Stores 16 trits per u32 as 2-bit codes; matmul is an ordinary i8 triple loop; mod-3 add and multiply. | use `ternary-compression` |
| [`ternary-bridge`](https://crates.io/crates/ternary-bridge) 0.1.0 | Converts trit vectors among three byte formats and copies fields between paired structs. | not kept up |
| [`ternary-captain`](https://crates.io/crates/ternary-captain) 0.1.0 | Plurality vote, specialist assignment and a successor list. | not kept up |
| [`ternary-cli`](https://crates.io/crates/ternary-cli) 0.1.0 | Command line that runs toy evolve, classify, benchmark, verify and ASCII-picture commands; depends on no ternary crate. | not kept up |
| [`ternary-compiler-optimizer`](https://crates.io/crates/ternary-compiler-optimizer) 0.1.0 | Peephole rewrites over a small trit instruction list that has no interpreter. | not kept up |
| [`ternary-constellation`](https://crates.io/crates/ternary-constellation) 0.1.0 | Named skill lists with a dependency sort and a size estimate. | not kept up |
| [`ternary-dispatch`](https://crates.io/crates/ternary-dispatch) 0.1.0 | A FIFO that runs four fixed element-wise operations on 16 packed trits with made-up latencies. | not kept up |
| [`ternary-federated`](https://crates.io/crates/ternary-federated) 0.1.0 | Several toy populations copy each other's best trit strings; an epsilon counter limits the rounds. | not kept up |
| [`ternary-fleet-integration`](https://crates.io/crates/ternary-fleet-integration) 0.1.0 | Counts -1/0/+1 votes, formats them as JSON and serves them from a small HTTP relay. | not kept up |
| [`ternary-gc`](https://crates.io/crates/ternary-gc) 0.1.0 | Mark-and-sweep over a HashMap of object records; frees no GPU memory. | not kept up |
| [`ternary-inference`](https://crates.io/crates/ternary-inference) 0.1.0 | Guesses values in gaps between runs of 'avoided' positions in a -1/0/+1 array using fixed confidences; a toy heuristic. | not kept up |
| [`ternary-lease`](https://crates.io/crates/ternary-lease) 0.1.0 | A tick-counted table of named leases; nothing is distributed. | not kept up |
| [`ternary-noether`](https://crates.io/crates/ternary-noether) 0.1.0 | Sums momenta, x^2+p^2 and x*py-y*px of i8 vectors and applies clamped shifts, quarter turns and reflections. | not kept up |
| [`ternary-sketch`](https://crates.io/crates/ternary-sketch) 0.1.0 | Rows of counters saturating in {-1,0,1}; a three-level membership hint. | not kept up |
| [`ternary-symbiont`](https://crates.io/crates/ternary-symbiont) 0.1.0 | Cosine similarity of trait vectors labelled mutualism/parasitism, plus fitness increments. | not kept up |
| [`ternary-temperament`](https://crates.io/crates/ternary-temperament) 0.1.0 | Lookup tables mapping a trit to one of three float weights. | not kept up |
| [`ternary-texture-memory`](https://crates.io/crates/ternary-texture-memory) 0.1.0 | Bounds-mode indexing and linear sampling over Vec arrays of a True/False/Unknown enum. | not kept up |

## Algorithms and everything else

| Crate | What it does | Use it? |
|---|---|---|
| [`a2ui-protocol`](https://crates.io/crates/a2ui-protocol) 0.1.0 | Message types and length/CRC framing for agent-to-UI messages. | **good** |
| [`agent-dna`](https://crates.io/crates/agent-dna) 0.1.0 | Bounded float genes with single-point crossover, mutation and Euclidean diversity. | **good** |
| [`agent-metamorphosis`](https://crates.io/crates/agent-metamorphosis) 0.1.0 | Fixed ability tables interpolated along a 0 to 3 position, threshold checks for phase changes and a log. | **good** |
| [`agent-motif`](https://crates.io/crates/agent-motif) 0.1.0 | Integer sequence transforms (inversion, retrograde, transpose and so on), edit distance and repeated-substring detection. | **good** |
| [`agent-shadow`](https://crates.io/crates/agent-shadow) 0.1.0 | Stores per-agent action logs and compares their counts, success rates and mean durations. | **good** |
| [`aho-corasick-rs`](https://crates.io/crates/aho-corasick-rs) 0.1.0 | Aho-Corasick multi-pattern matching. | **good** |
| [`ai-pasture`](https://crates.io/crates/ai-pasture) 0.1.0 | Toy tick-based farm: soil numbers, crop growth, livestock feeding and compost. | **good** |
| [`arithmetic-code`](https://crates.io/crates/arithmetic-code) 0.2.0 | Arithmetic coding of bytes. | **good** |
| [`avl-tree-rs`](https://crates.io/crates/avl-tree-rs) 0.1.0 | A generic AVL set with insert, delete, contains and in-order listing. | **good** |
| [`ba-capacity`](https://crates.io/crates/ba-capacity) 0.1.0 | Estimates a state-conditioned channel from observation counts and computes its capacity by Blahut-Arimoto with a state-permutation null. | **good** |
| [`band-tminus-rs`](https://crates.io/crates/band-tminus-rs) 0.1.0 | A small queue of tick-stamped events with a simulator that fires them in order. | **good** |
| [`branch-rct`](https://crates.io/crates/branch-rct) 0.1.0 | Tabulates two-arm outcomes by stratum and computes Fisher exact, Mantel-Haenszel odds ratio and Wilson intervals. | **good** |
| [`bridgekeeper`](https://crates.io/crates/bridgekeeper) 1.0.0 | A small loopback HTTP daemon that forwards chat, embedding and speech-to-text requests to two local model servers and reports their health. | **good** |
| [`bwt-compress`](https://crates.io/crates/bwt-compress) 0.2.0 | The Burrows-Wheeler transform, for compression. | **good** |
| [`by-bearing`](https://crates.io/crates/by-bearing) ? | How far away something is, from its direction alone. | **good** |
| [`cargo-line-tycoon-substrate`](https://crates.io/crates/cargo-line-tycoon-substrate) 0.2.0 | FNV-1a hashing, six regex prompt-injection flags, a hashed state cell and an in-memory message router with simple delivery rules. | **good** |
| [`categorical-agents`](https://crates.io/crates/categorical-agents) 0.1.3 | What agents can do, as objects of category theory. | **good** |
| [`causal-graph`](https://crates.io/crates/causal-graph) 0.1.0 | A DAG with cycle-rejecting edge insert, Kahn topological sort, ancestor/descendant and lowest-common-ancestor queries. | **good** |
| [`cellular-automata-rs`](https://crates.io/crates/cellular-automata-rs) 0.1.0 | Runs elementary (256 rules), Life-like, cyclic and Langton's ant cellular automata on a grid. | **good** |
| [`channel-capacity`](https://crates.io/crates/channel-capacity) 0.1.0 | How much a noisy channel can carry (Blahut-Arimoto). | **good** |
| [`compress-huffman-rs`](https://crates.io/crates/compress-huffman-rs) 0.2.1 | Huffman coding of bytes. | **good** |
| [`construct-core`](https://crates.io/crates/construct-core) 0.1.4 | Defines three layered traits and fixed lookup-table stubs for ESP, Pi and DGX that return Avoid/Explore/Choose by the first payload byte modulo a pattern, with hard-coded confidence. | **good** |
| [`convex-hull-rs`](https://crates.io/crates/convex-hull-rs) 0.2.1 | Convex hulls in two dimensions. | **good** |
| [`crate-graph`](https://crates.io/crates/crate-graph) 0.2.0 | Scans a folder of Rust projects and reports dependency layers, the longest chain and what breaks downstream when a crate changes. | **good** |
| [`cudaclaw`](https://crates.io/crates/cudaclaw) 0.2.2 | Hands commands to a running GPU kernel through a shared queue. | **good** |
| [`delaunay-triang-rs`](https://crates.io/crates/delaunay-triang-rs) 0.2.1 | Delaunay triangulation in two dimensions. | **good** |
| [`delta-encoder`](https://crates.io/crates/delta-encoder) 0.1.0 | Replaces each byte with its wrapping difference from the previous one, and reverses that. | **good** |
| [`dial-theory`](https://crates.io/crates/dial-theory) 0.1.0 | You can place 15 hand-scored schools of thought (or your own) on seven -1..1 axes and compare, blend, cluster and interpolate them. | **good** |
| [`ecc-codes`](https://crates.io/crates/ecc-codes) 0.2.1 | Error-correcting codes and checksums. | **good** |
| [`edge-conservation`](https://crates.io/crates/edge-conservation) 0.2.0 | Checks that parts sum to a total (and 2x2 determinants, entropy, KL) and emits a hand-written JSON summary. | **good** |
| [`edge-guardian`](https://crates.io/crates/edge-guardian) 0.1.0 | Records hand-fed or wall-clock serverless metrics and applies threshold rules to print a waste report. | **good** |
| [`eisenstein`](https://crates.io/crates/eisenstein) 0.4.1 | Eisenstein integers and the hexagonal lattice. | **good** |
| [`fair-shake`](https://crates.io/crates/fair-shake) 0.1.2 | Fair shuffles and weighted picks that others can check afterwards. | **good** |
| [`fenwick-tree-rs`](https://crates.io/crates/fenwick-tree-rs) 0.1.0 | Fenwick trees: 1-D, 2-D and range update with prefix sums. | **good** |
| [`first-bits`](https://crates.io/crates/first-bits) 0.1.0 | Exact nearest vectors, fast, by reading the first bits first. | **good** |
| [`guard2mask`](https://crates.io/crates/guard2mask) 0.1.6 | Turns simple guard rules into chip mask drawings (GDSII). | **good** |
| [`hodge-consensus`](https://crates.io/crates/hodge-consensus) 0.2.0 | Splits pairwise-comparison scores on a graph into a consistent ranking part, a triangle-cycle part and a remainder, and gives a normalised ranking of the items (HodgeRank). | **good** |
| [`holodeck-rust`](https://crates.io/crates/holodeck-rust) 0.4.0 | A TCP text-adventure server with gauges, threshold alerts, training programs, a chat system and a toy poker table, with optional LLM greetings. | **good** |
| [`holonomy-consensus`](https://crates.io/crates/holonomy-consensus) 0.3.0 | Finds one part that is off, by going round loops. Not a consensus protocol. | **good** |
| [`keel-ttl`](https://crates.io/crates/keel-ttl) 0.1.0 | Wraps data, tasks, agents and assertions with a time-to-live so a caller can filter out stale ones or decay their confidence. | **good** |
| [`markov-chain-rs`](https://crates.io/crates/markov-chain-rs) 0.1.0 | You can work with small discrete Markov chains: n-step distributions, stationary distribution by iteration, absorbing-chain expected steps, HMM Viterbi and forward. | **good** |
| [`musician-soul-v2`](https://crates.io/crates/musician-soul-v2) 0.1.0 | Turns note phrases into 32-number feature vectors and lets named 'personas' blend their most similar stored vectors over rounds, tracking influence weights and group labels; a user gets a toy generative-jam simulation. | **good** |
| [`numerics-interp`](https://crates.io/crates/numerics-interp) 0.1.0 | Linear, Lagrange, natural cubic spline and barycentric interpolation plus error bound helpers. | **good** |
| [`oxide-conservation`](https://crates.io/crates/oxide-conservation) 0.2.0 | Records a quantity before a computation and grades the after value as conserved, approximate or violated. | **good** |
| [`penrose-ks`](https://crates.io/crates/penrose-ks) 0.2.1 | Penrose tilings and a Kochen-Specker set. | **good** |
| [`penrose-memory`](https://crates.io/crates/penrose-memory) 1.2.2 | A memory for agents laid out on Penrose tiles. | **good** |
| [`phi-address`](https://crates.io/crates/phi-address) 0.2.0 | Hashes bytes with BLAKE2b into a 5-integer sum-zero vector, two 2-D projections, a 3-way colour and a 64-bit hash. | **good** |
| [`phi-lattice`](https://crates.io/crates/phi-lattice) 0.6.2 | Fields and operators on Penrose tilings and other quasilattices, with exact golden-ratio arithmetic. | **good** |
| [`population-scaling`](https://crates.io/crates/population-scaling) 0.2.0 | Runs a seeded rock-paper-scissors evolutionary game at several population sizes and fits power laws to the results. | **good** |
| [`pythagorean48`](https://crates.io/crates/pythagorean48) 0.3.0 | Sixty exact directions, for turning without drift. | **good** |
| [`pythagorean48-codes`](https://crates.io/crates/pythagorean48-codes) 0.1.3 | Codes for the 48 exact directions. | **good** |
| [`qthe`](https://crates.io/crates/qthe) 2.0.0 | Votes that can say "not known yet", with a bound on the doubt. | **good** |
| [`red-black-tree-rs`](https://crates.io/crates/red-black-tree-rs) 0.1.0 | Left-leaning red-black tree with rank and order statistics. | **good** |
| [`rigid-body`](https://crates.io/crates/rigid-body) 0.2.1 | Rigid bodies: mass, inertia, motion. | **good** |
| [`scheduling-rs`](https://crates.io/crates/scheduling-rs) 0.2.0 | Dispatching rules, Johnson two-machine flow shop, Moore-Hodgson, small branch-and-bound and greedy fleet, job-shop and resource schedulers. | **good** |
| [`segment-tree-rs`](https://crates.io/crates/segment-tree-rs) 0.1.0 | Segment tree for point update and range query, plus a lazy range-add tree for sum, min and max. | **good** |
| [`sheaf-cohomology`](https://crates.io/crates/sheaf-cohomology) 0.4.0 | Builds small cell complexes with per-cell vector spaces and computes dimensions of H0 and H1 from sheaf Laplacian kernels, plus Jacobi eigenvalues. | **good** |
| [`si-commitment-scheme`](https://crates.io/crates/si-commitment-scheme) 0.2.0 | Pedersen commitments over Ristretto, a Blake3 hash of polynomial coefficients and several self-test helpers. | **good** |
| [`si-deckhand-rs`](https://crates.io/crates/si-deckhand-rs) 0.1.0 | BM25 ranking over files read from disk, with a token-window snippet. | **good** |
| [`si-exocortex`](https://crates.io/crates/si-exocortex) 0.1.4 | Notes and links for agents. | **good** |
| [`si-homomorphic-hash`](https://crates.io/crates/si-homomorphic-hash) 0.2.0 | Sums SHA-256-derived multiples of the Ristretto base point as a set/multiset hash. | **good** |
| [`si-plato-core`](https://crates.io/crates/si-plato-core) 0.1.3 | Core types of the Plato rooms. | **good** |
| [`si-zero-knowledge`](https://crates.io/crates/si-zero-knowledge) 0.2.0 | Schnorr and DLEQ proofs over Ristretto, a sigma transcript struct, a Fiat-Shamir hash and a placeholder range proof. | **good** |
| [`silo-core`](https://crates.io/crates/silo-core) 0.1.2 | Algebra on balanced trits (-1, 0, 1). | **good** |
| [`spectral-fleet`](https://crates.io/crates/spectral-fleet) 0.2.0 | Builds an agent communication graph and reports Laplacian spectrum, spectral clusters, betweenness, cut vertices and suggested new links. | **good** |
| [`spectral-prosody`](https://crates.io/crates/spectral-prosody) 0.2.0 | Builds a time-proximity graph of speech or beat events, takes its largest Laplacian eigenpairs by power iteration, segments on one eigenvector, and exports notes. | **good** |
| [`string-search-rs`](https://crates.io/crates/string-search-rs) 0.1.0 | Exact substring search by naive, KMP, Rabin-Karp, Boyer-Moore bad-character, Z-algorithm and suffix array, returning match byte offsets. | **good** |
| [`symplectic-opt`](https://crates.io/crates/symplectic-opt) 0.1.2 | Optimisation with symplectic steps. | **good** |
| [`symplectic-spin`](https://crates.io/crates/symplectic-spin) 0.1.0 | Compares energy drift of Euler, symplectic Euler, Verlet and Yoshida integrators and returns square roots of graph Laplacian eigenvalues. | **good** |
| [`symtab-hc`](https://crates.io/crates/symtab-hc) 0.1.0 | Interns strings, hash-conses byte strings and keeps nested lexical scopes for a small compiler front end. | **good** |
| [`tack-and-tell`](https://crates.io/crates/tack-and-tell) 0.1.2 | A log that only grows, where each entry is linked to the last by a hash. | **good** |
| [`token-stream`](https://crates.io/crates/token-stream) 0.1.0 | A cursor over a vector of already-made tokens with spans, positions and a lookahead buffer; it has no lexer. | **good** |
| [`transition-channel`](https://crates.io/crates/transition-channel) 0.1.0 | A harness that runs ksim simulations through ba-capacity and branch-rct to re-run two published experiment results. | **good** |
| [`triple-snap`](https://crates.io/crates/triple-snap) 0.1.3 | Snaps measurements to exact Pythagorean coordinates. | **good** |
| [`undisguise`](https://crates.io/crates/undisguise) 0.1.0 | Whether two neural networks are the same one in disguise. | **good** |
| [`which-way`](https://crates.io/crates/which-way) ? | How strongly a push acts, measured with a coin. | **good** |
| [`ab-testing`](https://crates.io/crates/ab-testing) 0.1.0 | Compares two variants with a 2x2 chi-squared statistic and a Welch t statistic, using made-up p-value formulas. | wait for 0.1.1 |
| [`agent-contrapuntal`](https://crates.io/crates/agent-contrapuntal) 0.1.0 | Scores two integer note lines against a few counterpoint rules and an average interval consonance. | wait for 0.2.0 |
| [`agent-fermata`](https://crates.io/crates/agent-fermata) 0.1.0 | Timer-based pause objects with resume conditions, an event-gap detector and a periodic breath flag. | wait for 0.2.0 |
| [`agent-harmonic-field`](https://crates.io/crates/agent-harmonic-field) 0.1.0 | Pitch-class scales, chord function labels, common-tone modulation scores and in-scale ratios. | wait for 0.2.0 |
| [`agent-homeostasis`](https://crates.io/crates/agent-homeostasis) 0.1.0 | Gauges with setpoints, threshold rules that list corrective actions, a PID formula and health-weighted resource shares. | wait for 0.2.0 |
| [`agent-to-agent`](https://crates.io/crates/agent-to-agent) 0.1.0 | In-memory agent cards, a message struct with HMAC signing, sessions and a lookup router. | wait for 0.2.0 |
| [`ast-builder`](https://crates.io/crates/ast-builder) 0.1.0 | Arena AST with visitor traversal and a few rewrite passes. | wait for 0.2.0 |
| [`avoidance-cascade`](https://crates.io/crates/avoidance-cascade) 0.1.0 | Threshold detector for the share of agents avoiding, a reward-average choose/avoid rule, and a decaying 'explore the first N agents' counter. | wait for 0.2.0 |
| [`b-tree-rs`](https://crates.io/crates/b-tree-rs) 0.1.0 | You can use an in-memory B-tree set with insert, delete, lookup, ordered listing and range query. | wait for 0.1.1 |
| [`bid-engine`](https://crates.io/crates/bid-engine) 0.1.0 | English, Dutch, sealed-bid and Vickrey auction rules. | wait for 0.2.0 |
| [`capability-spec`](https://crates.io/crates/capability-spec) 0.2.0 | Parses a TOML agent description, checks type/status/confidence, does a topological sort and scores capabilities by confidence times an age factor. | wait for 0.3.0 |
| [`cathedral-probe`](https://crates.io/crates/cathedral-probe) 0.2.0 | Computes Laplacian eigenvalues of a small weighted graph (dense QR or short Lanczos) and derives connectivity, importance, resistance and clustering numbers from them. | wait for 0.3.0 |
| [`cfd-sim`](https://crates.io/crates/cfd-sim) 0.1.0 | Small finite-volume Euler, advection-diffusion, lattice Boltzmann D2Q9 and vortex solvers. | wait for 0.2.0 |
| [`cfg-construct`](https://crates.io/crates/cfg-construct) 0.1.0 | Basic-block graph with iterative dominators, dominance frontiers and natural loop detection. | wait for 0.2.0 |
| [`cmidi-conservation`](https://crates.io/crates/cmidi-conservation) 0.2.0 | Compares each agent's gamma+eta with its budget and the fleet sum with a total, and maps the results to note, velocity, chord label and reports. | wait for 0.3.0 |
| [`cmidi-core`](https://crates.io/crates/cmidi-core) 0.2.0 | Turns a list of tagged speech events into Standard MIDI File bytes and back, with a consonance-based overlap score. | wait for 0.3.0 |
| [`cocapn-cli`](https://crates.io/crates/cocapn-cli) 0.1.0 | ANSI tags, text progress bars, a markdown table formatter and a hard-coded chip benchmark table. | wait for 0.2.0 |
| [`cocapn-glue-core`](https://crates.io/crates/cocapn-glue-core) 0.1.0 | Message, beacon, sync and verification-trace types with postcard serialization, a small LRU cache and a Merkle root. | wait for 0.2.0 |
| [`codex-budget-guard`](https://crates.io/crates/codex-budget-guard) 0.1.0 | Subtracts token counts from three in-memory budgets and suggests a model from a list according to a phase from conservation-checker. | wait for 0.2.0 |
| [`collision-detect`](https://crates.io/crates/collision-detect) 0.1.0 | You can test AABB overlaps (brute-force broad phase) and run a GJK boolean overlap test on spheres and boxes; its penetration depth and normal are not real. | wait for 0.2.0 |
| [`compress-lz77-rs`](https://crates.io/crates/compress-lz77-rs) 0.1.0 | You can LZ77-encode bytes (greedy or lazy) into tokens, serialize them and decode them. | wait for 0.2.0 |
| [`compress-rle-rs`](https://crates.io/crates/compress-rle-rs) 0.1.0 | Byte run-length coding: (count,byte) pairs, PackBits and a 1-bit scanline RLE. | wait for 0.2.0 |
| [`compression-algorithms`](https://crates.io/crates/compression-algorithms) 0.1.0 | Huffman, arithmetic coding, BWT, LZ77 and LZW on small in-memory data. | wait for 0.2.0 |
| [`consensus-raft`](https://crates.io/crates/consensus-raft) 0.1.0 | You get Raft-like data structures (vote state, in-memory log, commit index, joint-majority check) to drive yourself; there is no network or simulation loop. | wait for 0.3.0 |
| [`convex-rs`](https://crates.io/crates/convex-rs) 0.1.0 | Big-M simplex, active-set QP, log-barrier interior point, proximal operators and set projections. | wait for 0.1.1 |
| [`crackle-runtime`](https://crates.io/crates/crackle-runtime) 0.2.0 | Collects named numbers from tasks and runs threshold checks for near neighbours, half-to-half mean shift, low variation and Pearson correlation, plus histogram entropy helpers. | wait for 0.3.0 |
| [`crystal-lattice`](https://crates.io/crates/crystal-lattice) 0.1.0 | Holds unit cells, Bravais type tables, Miller indices, defect records and point symmetry operations. | wait for 0.2.0 |
| [`db-internals`](https://crates.io/crates/db-internals) 0.1.0 | Teaching versions of B-tree, extendible hashing, WAL recovery, normalisation, serialisability and join ordering. | wait for 0.1.1 |
| [`decision-tree-rs`](https://crates.io/crates/decision-tree-rs) 0.1.0 | ID3/Gini decision tree, pruning, random forest and cross-validation. | wait for 0.1.1 |
| [`difftop-rs`](https://crates.io/crates/difftop-rs) 0.2.0 | Numerical midpoint integrals, finite-difference vector-field tools, form algebra on constant coefficients and a set of textbook constants. | wait for 0.3.0 |
| [`dodecet-encoder`](https://crates.io/crates/dodecet-encoder) 1.1.0 | 12-bit angles, three-phase motor currents and sensor words, in exact whole numbers. | wait for 1.2.0 |
| [`drone-fleet-ternary`](https://crates.io/crates/drone-fleet-ternary) 0.1.0 | A toy simulation of drones on a unit square with a fixed 56-weight ternary network, decaying target priorities, a vote count and a last-writer-wins state map. | wait for 0.2.0 |
| [`ergodic-theory`](https://crates.io/crates/ergodic-theory) 0.1.0 | Finite-state toy versions of ergodicity, mixing, entropy, Markov stationary distributions, Perron-Frobenius and Lyapunov exponents. | wait for 0.2.0 |
| [`ergodic-transport`](https://crates.io/crates/ergodic-transport) 0.1.1 | You can analyse a Markov chain of up to 64 states (stationary distribution, mixing time, simulation) and compute 1-D Wasserstein distance between histograms. | wait for 0.2.0 |
| [`evo-rs`](https://crates.io/crates/evo-rs) 0.1.0 | Genetic algorithm, differential evolution, NSGA-II and GP on real vectors. | wait for 0.1.1 |
| [`evolving-sheaf`](https://crates.io/crates/evolving-sheaf) 0.1.0 | You can compute how the smallest nonzero Laplacian eigenvalue of a graph with time-varying edge weights changes over time. | wait for 0.2.0 |
| [`extensive-form`](https://crates.io/crates/extensive-form) 0.1.0 | Builds game trees and solves perfect-information games by backward induction. | wait for 0.2.0 |
| [`feistel-net`](https://crates.io/crates/feistel-net) 0.1.0 | You can experiment with a toy 64-bit Feistel block cipher, an S-box type and bit permutations; not for protecting data. | wait for 0.2.0 |
| [`finite-difference-pde`](https://crates.io/crates/finite-difference-pde) 0.1.0 | 1D heat (FE/BE/CN), wave, advection-diffusion and 2D Poisson finite-difference solvers on dense grids. | wait for 0.2.0 |
| [`fir-filter`](https://crates.io/crates/fir-filter) 0.1.0 | Windowed-sinc low/high/band-pass and band-stop FIR design, direct convolution and magnitude response. | wait for 0.2.0 |
| [`forge-data`](https://crates.io/crates/forge-data) 0.1.0 | Parses CSV, TSV and JSON into value maps with filter, sort, aggregate and re-serialization. | wait for 0.2.0 |
| [`forge-flux`](https://crates.io/crates/forge-flux) 0.1.0 | Splits text, CSV, JSON, subtitles, code, bytes and sensor lines into tiles, applies closures and placeholder transforms, and joins them. | wait for 0.2.0 |
| [`forge-subtitle`](https://crates.io/crates/forge-subtitle) 0.1.0 | Parses, writes, shifts, merges and splits SRT and VTT cues. | wait for 0.2.0 |
| [`grand-pattern`](https://crates.io/crates/grand-pattern) 0.1.0 | Keeps per-room lists of 8-number readings, predicts the next one from the running mean plus its change, and passes means along graph edges. | wait for 0.2.0 |
| [`graph-coloring-rs`](https://crates.io/crates/graph-coloring-rs) 0.1.0 | Colours graphs by greedy, Welsh-Powell, DSATUR and exhaustive backtracking, with clique and degree bounds. | wait for 0.2.0 |
| [`graph-search-rs`](https://crates.io/crates/graph-search-rs) 0.1.0 | You can run BFS, DFS, Dijkstra, Bellman-Ford, A*, topological sort and strongly connected components on a small directed weighted graph. | wait for 0.2.0 |
| [`groovemesh-plr`](https://crates.io/crates/groovemesh-plr) 0.1.0 | You can apply the neo-Riemannian P, L and R moves to major and minor triads, find shortest move sequences and measure voice-leading distance. | wait for 0.2.0 |
| [`grove-compiler`](https://crates.io/crates/grove-compiler) 0.1.0 | You can lex, parse, scope-check and constant-fold a tiny expression language; the 'bytecode' it emits cannot be executed or decoded. | wait for 0.2.0 |
| [`harmony-core`](https://crates.io/crates/harmony-core) 0.1.1 | Scores the timing of a user's actions for regularity and runs a four-state flow detector that says when to quiet notifications. | wait for 0.2.0 |
| [`heat-spectral`](https://crates.io/crates/heat-spectral) 0.1.0 | You can simulate heat diffusion on a weighted graph, apply a Chebyshev heat-kernel filter and estimate the Fiedler value. | wait for 0.2.0 |
| [`hodge-belief-rs`](https://crates.io/crates/hodge-belief-rs) 0.1.0 | Splits an edge flow on a belief network into gradient, curl and harmonic parts and flags cycles as echo chambers. | wait for 0.2.0 |
| [`holodeck-core`](https://crates.io/crates/holodeck-core) 0.1.0 | A small text-adventure style control room with connected rooms, sensor gauges, chat, mail and wall notes. | wait for 0.2.0 |
| [`huffman-entropy`](https://crates.io/crates/huffman-entropy) 0.1.0 | Static Huffman tree building, canonical codes, Shannon/Renyi/Tsallis entropy, Kraft check, and an 'adaptive' coder that is really a fixed-width code. | wait for 0.2.0 |
| [`interval-tree-rs`](https://crates.io/crates/interval-tree-rs) 0.1.0 | An unbalanced binary search tree over integer intervals with stabbing, overlap and containment queries. | wait for 0.2.0 |
| [`jev-quilt`](https://crates.io/crates/jev-quilt) 0.1.0 | Flags a reading that differs from the recent moving average by more than a floor and logs every reading in an FNV hash chain. | wait for 0.2.0 |
| [`knowledge-vault`](https://crates.io/crates/knowledge-vault) 0.1.0 | Splits files into chunks, stores them in SQLite with vectors and ranks them by cosine similarity or keyword counts; as shipped a user gets chunk storage and keyword search, not semantic search. | wait for 0.2.0 |
| [`ksim`](https://crates.io/crates/ksim) 0.1.0 | Simulates the 1D Kuramoto-Sivashinsky equation with an ETDRK4 spectral integrator, with snapshot and restore. | wait for 0.2.0 |
| [`line-sweep-rs`](https://crates.io/crates/line-sweep-rs) 0.1.0 | Finds intersecting segments, the closest pair of points and overlapping rectangles. | wait for 0.2.0 |
| [`lotka-beats`](https://crates.io/crates/lotka-beats) 0.1.0 | Runs a Lotka-Volterra model of competing genres and turns the population history into MIDI-like note events. | wait for 0.2.0 |
| [`lotka-volterra-agents`](https://crates.io/crates/lotka-volterra-agents) 0.1.0 | Simulates competing strategies with Lotka-Volterra equations (RK4), solves for the coexistence mix and judges its stability, so a user can predict which agent strategies survive together. | wait for 0.2.0 |
| [`memory-crystal`](https://crates.io/crates/memory-crystal) 0.1.0 | Stores text as JSON tiles (truncated past 512 bytes) with extracted numbers, names and quotes, a forgetting curve and recall by tile id. | wait for 0.2.0 |
| [`merkle-proof-tree`](https://crates.io/crates/merkle-proof-tree) 0.1.0 | Builds a Merkle tree over byte strings, produces and checks inclusion proofs and recomputes the root after leaf updates, with a home-made non-cryptographic hash. | wait for 0.2.0 |
| [`midi-flux-bridge`](https://crates.io/crates/midi-flux-bridge) 0.1.0 | Turns per-agent beat intervals into a list of wait and signal instructions and replays it. | wait for 0.2.0 |
| [`modem-core`](https://crates.io/crates/modem-core) 0.1.0 | Maps bits or symbols to ASK/FSK/PSK/QAM sample vectors, demodulates them, and computes BER and theoretical curves. | wait for 0.2.0 |
| [`monge-rs`](https://crates.io/crates/monge-rs) 0.1.0 | Computes homothetic centres, radical axes and lifted-sphere normals for circles and spheres, and moves three agents toward their homothetic centres. | wait for 0.2.0 |
| [`negative-space-testing`](https://crates.io/crates/negative-space-testing) 0.2.0 | Runs predicates that must be false, a lower-bound-only quantity check, deferred assertions, a small graph spectrum and simplicial homology over test coverage. | wait for 0.3.0 |
| [`network-science`](https://crates.io/crates/network-science) 0.1.0 | Undirected/directed graphs with centralities, a greedy local-move clustering, label propagation, epidemics, percolation and random graph models. | wait for 0.2.0 |
| [`nmea-journal`](https://crates.io/crates/nmea-journal) 0.1.0 | Appends JSON events to a single-writer JSONL log that recovers from a torn last line, and parses checksummed NMEA 0183 marine sensor sentences. | wait for 0.2.0 |
| [`noether-guard`](https://crates.io/crates/noether-guard) 0.1.0 | Watches time series of energy, momentum and angular momentum and reports drift beyond a tolerance. | wait for 0.2.0 |
| [`numerics-ode`](https://crates.io/crates/numerics-ode) 0.1.0 | You can solve scalar ODEs with Euler, RK4, AB2 and adaptive Dormand-Prince, and vector systems with the first three. | wait for 0.2.0 |
| [`optimization-algorithms`](https://crates.io/crates/optimization-algorithms) 0.1.0 | Gradient descent variants, Nelder-Mead, simulated annealing, particle swarm, penalty/barrier methods and NSGA-II helpers. | wait for 0.1.1 |
| [`palaver-math`](https://crates.io/crates/palaver-math) 0.1.1 | Moves participants' opinion vectors toward an influence-weighted centre, groups them into coalitions and builds dialogue trees. | wait for 0.2.0 |
| [`persistence-agent`](https://crates.io/crates/persistence-agent) 0.1.0 | Computes persistent homology barcodes of a point cloud with Vietoris-Rips and labels the cloud with an agent archetype. | wait for 0.2.0 |
| [`pincher-cli`](https://crates.io/crates/pincher-cli) 0.1.0 | Command-line front end for pincher-core: status, teach, match, do, pack, unpack, run, plus several placeholder commands. | wait for 0.2.0 |
| [`pincher-core`](https://crates.io/crates/pincher-core) 0.1.0 | Stores intent->action pairs in SQLite, matches input by exact string or embedding similarity (trigram hashing unless an ONNX model is present) and runs SQL, shell or built-in actions; also holds graph, resource-control and packaging helpers. | wait for 0.2.0 |
| [`plato_query_parser`](https://crates.io/crates/plato_query_parser) 0.1.0 | Tokenizes a search string into field clauses, tags and keywords and can print them as a SQL string. | wait for 0.2.0 |
| [`qprobe`](https://crates.io/crates/qprobe) 0.1.1 | You can keep a library of check questions with known answers, record hash-chained answers from a judge (model or tool), and report a Beta-Bernoulli calibration status per judge. | wait for 0.2.0 |
| [`queueing-theory`](https://crates.io/crates/queueing-theory) 0.1.0 | Closed-form M/M/1, M/M/c, M/G/1, Erlang B/C, birth-death, priority-queue and Jackson-network metrics plus server staffing search. | wait for 0.2.0 |
| [`rate-distortion`](https://crates.io/crates/rate-distortion) 0.1.0 | You can compute distortion measures, scalar quantizers (uniform and Lloyd-Max), Gaussian rate-distortion formulas, and the mutual information of a channel you supply. | wait for 0.2.0 |
| [`reg-alloc`](https://crates.io/crates/reg-alloc) 0.1.0 | Computes block-level live sets, builds an interference graph and graph-colours virtual registers, for a user writing a toy compiler back end. | wait for 0.2.0 |
| [`renormalization-group`](https://crates.io/crates/renormalization-group) 0.1.0 | Block-averages lists of agents and iterates Ising, Gaussian and Wilson-Fisher coupling flows to find fixed points and check exponent identities. | wait for 0.2.0 |
| [`robo-kalman-filter`](https://crates.io/crates/robo-kalman-filter) 0.1.0 | Linear, extended and unscented Kalman filters on Vec<Vec<f64>> matrices. | wait for 0.2.0 |
| [`robo-kinematics`](https://crates.io/crates/robo-kinematics) 0.1.0 | Forward kinematics from DH parameters, damped least-squares and 2-link inverse kinematics, numerical Jacobian and sampled workspace. | wait for 0.2.0 |
| [`robo-motion-planning`](https://crates.io/crates/robo-motion-planning) 0.1.0 | Plans 2D paths around circles and rectangles with RRT, potential fields or grid A*, and makes velocity-profile trajectories. | wait for 0.2.0 |
| [`robo-pid-control`](https://crates.io/crates/robo-pid-control) 0.1.0 | PID and cascade controllers with anti-windup variants, tuning rules and a relay auto-tuner. | wait for 0.2.0 |
| [`robo-slam-core`](https://crates.io/crates/robo-slam-core) 0.1.0 | Offers an occupancy grid with ray updates, a particle filter, a landmark list and SE(2) pose math; a user can reuse the grid and pose code. | wait for 0.2.0 |
| [`rusty-series`](https://crates.io/crates/rusty-series) 0.1.0 | Time-series statistics, additive/multiplicative decomposition, a simplified AR/ARMA/ARIMA, smoothing, change point and anomaly detection, and an O(n^2) DFT. | wait for 0.2.0 |
| [`secret-share`](https://crates.io/crates/secret-share) 0.1.0 | Splits a 61-bit number into Shamir or additive shares and rebuilds it; usable as a teaching demo only. | wait for 0.2.0 |
| [`session-miner`](https://crates.io/crates/session-miner) 0.1.0 | CLI that pulls tool calls, errors and token usage out of OpenClaw JSONL with hand-rolled string matching and counts repeats. | wait for 0.2.0 |
| [`sheaf-agents`](https://crates.io/crates/sheaf-agents) 0.1.0 | Builds a graph with vectors on nodes and linear maps on edges, forms the sheaf Laplacian and runs diffusion to bring agents into agreement; diffusion and disagreement detection are usable. | wait for 0.2.0 |
| [`sheaf-coherence`](https://crates.io/crates/sheaf-coherence) 0.1.1 | Sheaf Laplacian on a graph with vector stalks, giving an alignment score for agent beliefs. | wait for 0.2.0 |
| [`si-conservation-enforcer`](https://crates.io/crates/si-conservation-enforcer) 0.1.1 | A small register VM with an assembler that runs policies over word counts, repetition, word overlap and entropy of an LLM reply and replaces blocked replies. | wait for 0.2.0 |
| [`si-flux-compiler`](https://crates.io/crates/si-flux-compiler) 0.1.0 | Two-pass assembler, disassembler and opcode/register-byte checker for a FLUX instruction set. | wait for 0.2.0 |
| [`si-merkle-tree`](https://crates.io/crates/si-merkle-tree) 0.1.0 | Binary or 4-ary padded Merkle tree with path proofs and a two-hash 'consistency proof'. | wait for 0.2.0 |
| [`si-secret-sharing`](https://crates.io/crates/si-secret-sharing) 0.1.0 | Shamir split and Lagrange reconstruction over a 127-bit prime, plus a mock Feldman commitment. | wait for 0.2.0 |
| [`si-security-audit-room`](https://crates.io/crates/si-security-audit-room) 0.1.0 | 13 regex checks over the added lines of a diff, rendered as an approve/block report. | wait for 0.2.0 |
| [`simulated-anneal`](https://crates.io/crates/simulated-anneal) 0.1.0 | Minimises a user-supplied energy function by simulated annealing with several cooling schedules and restarts. | wait for 0.2.0 |
| [`snapkit-rs`](https://crates.io/crates/snapkit-rs) 0.1.0 | Keeps string key-value snapshots and diffs, merges, checksums and run-length compresses them. | wait for 0.2.0 |
| [`solid-mechanics`](https://crates.io/crates/solid-mechanics) 0.1.0 | You can do textbook elasticity: stress/strain tensors, Hooke's law, Mohr's circle, point-load and cantilever beam formulas, 1-D bar finite elements and von Mises/Tresca checks. | wait for 0.2.0 |
| [`spectral-conservation`](https://crates.io/crates/spectral-conservation) 0.1.0 | Computes spectral gap plus eigenvalue entropy of a symmetric matrix and tracks its coefficient of variation over steps. | wait for 0.2.0 |
| [`spectral-est`](https://crates.io/crates/spectral-est) 0.1.0 | Periodogram, Bartlett, Welch and Yule-Walker AR spectrum estimates using a direct DFT. | wait for 0.2.0 |
| [`spectral-fingerprint`](https://crates.io/crates/spectral-fingerprint) 0.1.0 | Turns an S-expression syntax tree into a 64-number graph-spectrum vector and compares them to find similar code. | wait for 0.2.0 |
| [`spectral-graph-v2`](https://crates.io/crates/spectral-graph-v2) 0.1.0 | Computes Laplacian spectra, Fiedler splits and edge sensitivities for small weighted graphs. | wait for 0.2.0 |
| [`spreadsheet-engine`](https://crates.io/crates/spreadsheet-engine) 0.1.0 | You can hold a grid of cells with dependencies and evaluate formula cells in topological order; 'agent', 'training', 'simulation' and MIDI cells are placeholders. | wait for 0.2.0 |
| [`spreadsheet-formulas`](https://crates.io/crates/spreadsheet-formulas) 0.1.0 | Tokenizes, parses and evaluates a small spreadsheet formula language; EVOLVE just multiplies the maximum by 1.01 per generation. | wait for 0.2.0 |
| [`spreadsheet-plr-bridge`](https://crates.io/crates/spreadsheet-plr-bridge) 0.1.0 | Applies neo-Riemannian P, L and R chord transformations to named cells with a voice-leading budget. | wait for 0.2.0 |
| [`strategy-ecology`](https://crates.io/crates/strategy-ecology) 0.1.0 | Runs a five-species Lotka-Volterra simulation of named agent strategies with diversity indices and perturbation tests. | wait for 0.2.0 |
| [`strategy-transfer`](https://crates.io/crates/strategy-transfer) 0.1.0 | Random-searches ternary vectors against toy fitness functions and checks whether the best one for one function also scores well on another. | wait for 0.2.0 |
| [`superinstance-core`](https://crates.io/crates/superinstance-core) 0.1.0 | A minimal entity table with typed HashMap component storage and deferred despawn. | wait for 0.1.1 |
| [`superinstance-ffi`](https://crates.io/crates/superinstance-ffi) 0.1.0 | C functions: norms, edge counts, i64 product, 48-sector encoding, L1 distance, byte matching, violation count, linear interpolation and deadband. | wait for 0.2.0 |
| [`superinstance-keel`](https://crates.io/crates/superinstance-keel) 0.1.0 | A CLI that writes a project skeleton of TOML and README files, records refit notes, deletes pruned paths and prints hardware info. | wait for 0.1.1 |
| [`symplectic-fleet`](https://crates.io/crates/symplectic-fleet) 0.1.0 | Integrates simple Hamiltonian systems with Verlet or implicit midpoint and checks symplecticity, Noether quantities and Poisson brackets. | wait for 0.2.0 |
| [`symplectic-geometry`](https://crates.io/crates/symplectic-geometry) 0.1.0 | Integrates quadratic Hamiltonians with Euler, symplectic Euler and Stormer-Verlet and builds symplectic matrices by matrix exponential. | wait for 0.2.0 |
| [`t-minus`](https://crates.io/crates/t-minus) 0.1.0 | You can schedule events in SQLite, record attendee confirmations toward a quorum, run a tick that fires or flags due events, and order campaign events by dependency. | wait for 0.2.0 |
| [`tauri-app-size-guardian`](https://crates.io/crates/tauri-app-size-guardian) 0.2.0 | Measures app bundle and binary sizes, keeps a history file and checks size budgets. | wait for 0.3.0 |
| [`tda-rs`](https://crates.io/crates/tda-rs) 0.1.0 | Builds Rips, Cech and alpha complexes, reduces boundary matrices for persistence, and offers diagram distances, landscapes, Mapper and bootstrap. | wait for 0.2.0 |
| [`tool-judge`](https://crates.io/crates/tool-judge) 0.1.0 | You can match an argv against ordered deny/ask/allow glob rules, with grants scoped from task to user. | wait for 0.2.0 |
| [`topo-merge`](https://crates.io/crates/topo-merge) 0.1.0 | Pools several agents' point sets and computes connected-component (H0) and a rough loop (H1) persistence, scoring each feature by how many agents also see it. | wait for 0.2.0 |
| [`topo-sonata`](https://crates.io/crates/topo-sonata) 0.1.0 | Builds simplicial complexes from chord note sets, computes their persistent homology and checks voice-leading distances and parallel intervals. | wait for 0.2.0 |
| [`training-throttle`](https://crates.io/crates/training-throttle) 0.1.1 | You can turn several weighted, smoothed load signals into a throttle factor, and use a per-call token bucket. | wait for 0.2.0 |
| [`triplet-miner`](https://crates.io/crates/triplet-miner) 0.1.0 | Ranks candidate negative texts for a metric-learning triplet by word-overlap (Jaccard) similarity and filters triplets by length and duplicates. | wait for 0.2.0 |
| [`uv-cache-guardian`](https://crates.io/crates/uv-cache-guardian) 0.1.0 | A CLI that measures the size of the uv cache directory, compares it with a disk limit, and prints package-overlap statistics from dependency lists and CI history. | wait for 0.2.0 |
| [`wasserstein-agents`](https://crates.io/crates/wasserstein-agents) 0.1.0 | Computes approximate optimal-transport plans and W2 distances between weighted point sets (only trustworthy for very small distances). | wait for 0.2.0 |
| [`west-african-math`](https://crates.io/crates/west-african-math) 0.1.1 | A grab bag: story store with time decay, hash-derived glyphs, weighted-average consensus, an Oware board, base-20 digits, unit conversions, primes and Fibonacci. | wait for 0.2.0 |
| [`witness-topology`](https://crates.io/crates/witness-topology) 0.1.1 | Builds simplices from each sample's k nearest landmarks and computes low Betti numbers. | wait for 0.2.0 |
| [`zword-receipts`](https://crates.io/crates/zword-receipts) 0.3.0 | Turns a binary-analysis sweep slice into hash-chained, signed JSONL receipts in several dialects and verifies or appends to them. | wait for 0.4.0 |
| [`zword-receipts-mcp`](https://crates.io/crates/zword-receipts-mcp) 0.2.0 | An MCP server over stdio that lets a model read, verify and append signed hash-chained receipts stored in JSONL files. | wait for 0.3.0 |
| [`account-model`](https://crates.io/crates/account-model) 0.1.0 | You can keep an in-memory map of accounts and move, mint and burn u64 balances with a nonce check and snapshot/rollback. | has known faults |
| [`agent-identity`](https://crates.io/crates/agent-identity) 0.1.0 | A registry of ids with roles, expiry and a revocation list. | has known faults |
| [`agent-rhythm`](https://crates.io/crates/agent-rhythm) 0.1.0 | Computes inter-onset interval statistics, autocorrelation period guesses, tempo changes and grid overlap with a few drum patterns. | has known faults |
| [`caching-service`](https://crates.io/crates/caching-service) 0.1.0 | You can cache key/value pairs in memory with a capacity limit, least-recently-used eviction (linear scan), per-entry TTL and hit/miss counts. | has known faults |
| [`capability-pushdown`](https://crates.io/crates/capability-pushdown) 0.1.0 | Compares a feature tier with a device tier and lists canned degradations; keeps versions of the resulting config in memory. | has known faults |
| [`cocapn-explain`](https://crates.io/crates/cocapn-explain) 0.1.0 | Weight-times-value attribution for a linear score plus a permutation importance estimate. | has known faults |
| [`cosmic-web`](https://crates.io/crates/cosmic-web) 0.1.0 | You can cluster points by linking distance, build a 2-D Gaussian density grid, find empty grid regions, take minimum-spanning-tree paths, and compute pair-distance, spectrum, box-counting and graph centrality statistics. | has known faults |
| [`counterpoint-engine`](https://crates.io/crates/counterpoint-engine) 0.1.0 | You can check two MIDI note lines against a few first-species counterpoint rules and get a score. | has known faults |
| [`dial-ecology`](https://crates.io/crates/dial-ecology) 0.1.0 | Simulates Lotka-Volterra competition between named traditions, with overlap taken from their distance in a feature space, plus diversity indices. | has known faults |
| [`free-probability`](https://crates.io/crates/free-probability) 0.1.0 | You can convert between moments and free cumulants, add free variables, and evaluate the Marchenko-Pastur law. | has known faults |
| [`grove-ast`](https://crates.io/crates/grove-ast) 0.1.0 | You get AST data types for a tiny language, a constant folder, variable substitution and renaming, a visitor, and balanced-ternary Trit/Tryte arithmetic. | has known faults |
| [`meta-agent`](https://crates.io/crates/meta-agent) 0.1.0 | In-memory task and agent registry with priority dispatch, critical path and a tick simulation. | has known faults |
| [`musician-soul`](https://crates.io/crates/musician-soul) 0.1.0 | Turns note lists into 32-number feature vectors, stores them, and answers a phrase with a confidence-weighted average of the nearest ones. | has known faults |
| [`nautic-sensors`](https://crates.io/crates/nautic-sensors) 0.1.0 | NMEA 0183 parser for five sentence types, a heading PID, deadband checks and a list of depth points. | has known faults |
| [`open-mind-capability-discovery`](https://crates.io/crates/open-mind-capability-discovery) 0.1.0 | Scans a directory tree for CAPABILITY.toml files, lists declared integrations, suggests missing ones and topologically sorts them, so a user can see how their crates are meant to connect. | has known faults |
| [`pythagorean-snap`](https://crates.io/crates/pythagorean-snap) 0.1.0 | You can snap a direction angle (measured from the +y axis) to a nearby integer Pythagorean triple with hypotenuse up to a limit. | has known faults |
| [`pythagorean-treemap`](https://crates.io/crates/pythagorean-treemap) 0.1.0 | Counts Pythagorean triples by direction angle and draws the counts as a treemap in ASCII. | has known faults |
| [`ratatui-guardian`](https://crates.io/crates/ratatui-guardian) 0.2.0 | A manual stopwatch and cell counter for named widgets with budget limits, four heuristics and JSON/CSV/Prometheus output; it does not depend on or hook into ratatui rendering. | has known faults |
| [`renormalization-agent`](https://crates.io/crates/renormalization-agent) 0.1.0 | Coarse-grains a time series and integrates user-supplied beta functions, with a Newton fixed-point finder. | has known faults |
| [`room-dds-bridge`](https://crates.io/crates/room-dds-bridge) 0.1.0 | Groups connected rooms into numbered domains and emits a JSON config of topic names; no DDS library is involved. | has known faults |
| [`sheaf-spectral`](https://crates.io/crates/sheaf-spectral) 0.1.0 | Builds the sheaf Laplacian of a graph with restriction maps, its eigendecomposition, heat-style diffusion, harmonic projection and an untrainable 'sheaf network' forward pass. | has known faults |
| [`snapkit`](https://crates.io/crates/snapkit) 0.1.0 | You can snap 2-D points to the Eisenstein (hexagonal) lattice, snap timestamps to a beat grid, compute entropy/autocorrelation/Hurst of a series, and find lagged correlations between activity traces. | has known faults |
| [`sonar-vision`](https://crates.io/crates/sonar-vision) 0.1.0 | Generates sonar pulses, picks echo peaks, does delay-and-sum beamforming and matched filtering and maps echoes to x,y. | has known faults |
| [`spectral-intelligence`](https://crates.io/crates/spectral-intelligence) 0.1.0 | A command-line tool that spectrally clusters a neighbour list of up to 512 vectors and scores drift between snapshots. | has known faults |
| [`stitch-substrate`](https://crates.io/crates/stitch-substrate) 0.4.1 | Gives each tenant a per-tick budget, writes accepted actions to an FNV hash-chained JSONL ledger and re-audits that ledger. | has known faults |
| [`storage-guardian`](https://crates.io/crates/storage-guardian) 0.1.0 | A command-line tool that walks a directory and reports duplicate files by SHA-256, files not accessed for N days, temp/cache files and directories over 1 GB. | has known faults |
| [`substrate-witness-log`](https://crates.io/crates/substrate-witness-log) 0.1.0 | Appends observations to a vector, each entry carrying an FNV-1a hash of itself and the previous hash. | has known faults |
| [`tensor-midi`](https://crates.io/crates/tensor-midi) 0.1.0 | Computes note or turn timings for a set of agents from tempo, per-agent offsets and nudges, assigned round robin. | has known faults |
| [`thermodynamics`](https://crates.io/crates/thermodynamics) 0.1.0 | Textbook one-line thermodynamic formulas (ideal/van der Waals gas, Carnot, entropy, partition functions, heat transfer) plus an 'agent energy budget' helper. | has known faults |
| [`tropical-synth`](https://crates.io/crates/tropical-synth) 0.1.0 | Picks synth patches from the winning term of a max-plus polynomial, morphs between them and emits MIDI CC values. | has known faults |
| [`wave-conservation`](https://crates.io/crates/wave-conservation) 0.1.1 | Simulates a wave equation on a graph Laplacian and computes its eigenmodes with Jacobi rotations. | has known faults |
| [`zeitgeist-protocol`](https://crates.io/crates/zeitgeist-protocol) 0.1.0 | A five-field alignment struct merged field-wise with min/max/OR, CBOR-encoded in a custom packet with an XOR parity byte. | has known faults |
| [`aabb-collision`](https://crates.io/crates/aabb-collision) 0.1.0 | Axis-aligned bounding box overlap and containment tests. | use `collision-detect` |
| [`agent-audience`](https://crates.io/crates/agent-audience) 0.1.0 | Stores ratings and feedback and computes means, median, standard deviation, a net promoter-like score and a verdict string. | not kept up |
| [`agent-counterpoint`](https://crates.io/crates/agent-counterpoint) 0.1.0 | Labels intervals and motion between integer pitches of several voices and averages them into a score. | use `fleet-midi-harmonizer` |
| [`agent-manifest`](https://crates.io/crates/agent-manifest) 0.1.0 | A capability list struct with level filtering and a few required-field checks. | use `agent-identity` |
| [`agent-rubato`](https://crates.io/crates/agent-rubato) 0.1.0 | Tempo values, eased tempo curves, a beat-interval BPM follower and a tempo map. | use `fleet-midi-pulse` |
| [`evolution-ternary`](https://crates.io/crates/evolution-ternary) 0.1.0 | A genetic algorithm over vectors of 0/1/2 with tournament, roulette and rank selection. | not kept up |
| [`fluxvm`](https://crates.io/crates/fluxvm) 0.1.1 | A small register VM for 32-bit integers with a line assembler, message structs, and four regex phrases that compile to it. | use `flux-vm` |
| [`forge-code`](https://crates.io/crates/forge-code) 0.1.0 | Splits source text into function, type, import and comment pieces by line prefixes and brace or indent counting. | use `forge-text` |
| [`forge-image`](https://crates.io/crates/forge-image) 0.1.0 | Splits a raw pixel buffer into grid, row or column tiles with mean brightness, variance and a threshold edge fraction. | use `forge-code` |
| [`forge-sensor`](https://crates.io/crates/forge-sensor) 0.1.0 | Parses 'type:value:unit@ms' lines into records and computes min, max, mean and standard deviation. | use `forge-image` |
| [`forge-text`](https://crates.io/crates/forge-text) 0.1.0 | Splits text into paragraphs, sentences, lines or words and guesses among four languages by substring counts. | use `forge-flux` |
| [`hodge-belief`](https://crates.io/crates/hodge-belief) 0.1.0 | Splits a vector on a graph into its part in the Laplacian kernel (the per-component average) and the remainder, with entropy and KL helpers. | use `hodge-belief-rs` |
| [`observation-primitive`](https://crates.io/crates/observation-primitive) 0.1.0 | A record of subject, predicate, object, issuer and time with an FNV-1a id, plus an opcode enum and a hash-to-int16 helper. | use `stitch-substrate` |
| [`sheaf-gossip`](https://crates.io/crates/sheaf-gossip) 0.1.0 | Measures how much neighbouring rooms' number vectors differ and repeatedly averages or votes until they agree. | use `sheaf-agents` |
| [`substrate-attest`](https://crates.io/crates/substrate-attest) 0.1.0 | Builds an attestation record with a clamped trust score and takes the geometric mean of several. | use `flux-trust` |
| [`substrate-contest`](https://crates.io/crates/substrate-contest) 0.1.0 | Builds a counter-observation record pointing at another id. | not kept up |
| [`substrate-delegate`](https://crates.io/crates/substrate-delegate) 0.1.0 | Builds a delegation record listing capability strings. | not kept up |
| [`substrate-merger`](https://crates.io/crates/substrate-merger) 0.1.0 | Builds a record listing the sorted ids of several observations under the first one's subject and predicate. | not kept up |
| [`substrate-revoke`](https://crates.io/crates/substrate-revoke) 0.1.0 | Builds a revocation record naming an observation id. | not kept up |
| [`substrate-withdraw`](https://crates.io/crates/substrate-withdraw) 0.1.0 | Builds a withdrawal record with a fixed 'private' visibility string. | not kept up |
| [`superinstance-protocol`](https://crates.io/crates/superinstance-protocol) 0.1.0 | JSON message struct with a base64 MessagePack payload, a trit-vector sum comparison and a TTL check from the UUIDv7 timestamp. | use `fleet-bottle` |
| [`terminal-entropy-harness`](https://crates.io/crates/terminal-entropy-harness) 0.1.0 | Counts lines edited since the last test run and maps them to a 0-1 nag score with 1-exp(-k*lines). | not kept up |
| [`ackermann_function`](https://crates.io/crates/ackermann_function) 0.1.0 | A program meant to print a table of Ackermann values; it prints three rows and then never finishes. | not kept up |
| [`agent-anacrusis`](https://crates.io/crates/agent-anacrusis) 0.1.0 | Bookkeeping for preparation steps, a confidence-weighted mean of signals, an expected-value formula and a pass/fail checklist. | not kept up |
| [`agent-cadence-progress`](https://crates.io/crates/agent-cadence-progress) 0.1.0 | Maps a progress fraction or group mean onto five musical labels by thresholds and records drops in progress. | not kept up |
| [`agent-call-response`](https://crates.io/crates/agent-call-response) 0.1.0 | Stores calls, responses and caller-supplied quality scores and reports a weighted mean, pass rate and first-half/second-half difference. | not kept up |
| [`agent-choir`](https://crates.io/crates/agent-choir) 0.1.0 | Groups singers into four parts, scores each group by skill variance and preference, and moves surplus singers to short parts. | not kept up |
| [`agent-riff-v3`](https://crates.io/crates/agent-riff-v3) 0.3.0 | Records hand-supplied round scores, returns three fixed template spec strings and sums counters. | not kept up |
| [`agent-riff-v4`](https://crates.io/crates/agent-riff-v4) 0.4.0 | Keeps records of hand-supplied quality, surprise, line and test counts and derives averages and template strings. | not kept up |
| [`analog-spectral`](https://crates.io/crates/analog-spectral) 0.1.0 | A binary that prints one line; its damped-spring simulation code is private to the binary and cannot be called by anyone. | not kept up |
| [`concrete-token-demo`](https://crates.io/crates/concrete-token-demo) 0.1.0 | Binary that classifies random engine readings with threshold rules and an optional Ollama model, then prints a hard-coded accuracy table. | not kept up |
| [`dissertation-engine`](https://crates.io/crates/dissertation-engine) 0.1.0 | It runs five small simulations (a 1-D avoidance walker, biased coin flips, Lotka-Volterra, group selection) and prints whether each lands in a preset band. | not kept up |
| [`edge-detector`](https://crates.io/crates/edge-detector) 0.1.0 | You can run a 3x3 Sobel filter over an 8-bit grayscale image. | not kept up |
| [`energy-budget`](https://crates.io/crates/energy-budget) 0.1.0 | Prints Hello, world. | not kept up |
| [`entropy-conservation`](https://crates.io/crates/entropy-conservation) 0.1.1 | Computes Shannon/Renyi/Tsallis entropy, reports when it rises between snapshots, and adds small graph helpers (net flow, a decomposition, spectrum, merge distances). | not kept up |
| [`error-forest`](https://crates.io/crates/error-forest) 0.1.0 | GF(256) arithmetic, a small parity code with single-error correction, broken Reed-Solomon, interleaving and group parity, plus noise and gossip simulations. | not kept up |
| [`ferment-constraints`](https://crates.io/crates/ferment-constraints) 0.1.0 | Runs arc-consistency pruning with no search, then checks whether every domain has one value. | not kept up |
| [`fibration-timing`](https://crates.io/crates/fibration-timing) 0.1.1 | Small matrices for per-agent time-slot transport, holonomy of a path and a drift log. | not kept up |
| [`gpu-annealing`](https://crates.io/crates/gpu-annealing) 0.1.0 | Data structures for annealing trials, DAG node changes and conserved-total transfers that the caller drives. | not kept up |
| [`guardc`](https://crates.io/crates/guardc) 0.1.0 | Lowers a hand-built constraint IR to FLUX bytecode and writes a JSON certificate with SMT-style formula strings and hashes. | not kept up |
| [`hermes-construct`](https://crates.io/crates/hermes-construct) 0.1.0 | A Telegram/stdin loop that routes messages by keyword to a room, sends them to an LLM provider and logs tiles to SQLite, plus assorted spectral/statistics helpers and stub modules. | not kept up |
| [`holonomy-bounded`](https://crates.io/crates/holonomy-bounded) 0.1.0 | Walks six Eisenstein lattice directions and reports distance from origin next to step_count*epsilon. | not kept up |
| [`insight-engine`](https://crates.io/crates/insight-engine) 0.1.0 | A loop that picks among toy numeric experiments at random, counts hand-written 'anomaly' strings and multiplies by a novelty score. | not kept up |
| [`lighthouse-cli`](https://crates.io/crates/lighthouse-cli) 0.1.0 | A CLI that maps a task type to a hard-coded model name and checks stdin text for a few credential, deploy and overclaim substrings; it stores nothing between runs. | not kept up |
| [`mac-digest`](https://crates.io/crates/mac-digest) 0.1.0 | Computes tags named HMAC, CBC-MAC, CMAC and Poly1305-style using a home-made toy hash and toy block cipher; only useful as a teaching sketch, not for authenticating anything. | not kept up |
| [`negative-space-core`](https://crates.io/crates/negative-space-core) 0.1.0 | Counts labels marked avoided or chosen, divides them, and compares against the constant 294. | not kept up |
| [`noether-bridge`](https://crates.io/crates/noether-bridge) 0.1.0 | Multiplies a value by a per-symmetry coefficient and a vector length and checks the sum equals a chosen constant. | not kept up |
| [`penrose-lattice`](https://crates.io/crates/penrose-lattice) 0.1.0 | A demo program (no library) that splits graph edges in golden-ratio weights and prints spectral ratios. | not kept up |
| [`persistent-sheaf`](https://crates.io/crates/persistent-sheaf) 0.1.0 | Builds Vietoris-Rips complexes over thresholds, forms a vertex sheaf Laplacian, and records Betti-number changes as bars. | not kept up |
| [`polln`](https://crates.io/crates/polln) 0.1.0 | Returns the string '0.1.0'; a user can do nothing with it. | not kept up |
| [`renormalization-learning`](https://crates.io/crates/renormalization-learning) 0.1.0 | Block-averages a square grid of numbers repeatedly and fits a few log-log slopes. | not kept up |
| [`ring-sign`](https://crates.io/crates/ring-sign) 0.1.0 | A toy imitation of linkable ring signatures over small integers; useful only to illustrate the loop structure. | not kept up |
| [`si-exocortex-rs`](https://crates.io/crates/si-exocortex-rs) 0.1.0 | A stub with one hello() function. | not kept up |
| [`sonar-vision-physics`](https://crates.io/crates/sonar-vision-physics) 1.0.0 | Returns rough underwater light absorption, a temperature profile, sound speed and seabed reflectivity for a depth. | not kept up |
| [`starter-shell`](https://crates.io/crates/starter-shell) 0.1.0 | A program that prints CPU architecture, core count, RAM and which compilers are on PATH. | not kept up |
| [`tropical-neural`](https://crates.io/crates/tropical-neural) 0.1.0 | Evaluates max-plus polynomials and max-plus attention; its ReLU-network conversion does not work. | not kept up |
| [`lattice-crypto-rs`](https://crates.io/crates/lattice-crypto-rs)  | Toy LWE bit encryption, Ring-LWE structures, Gaussian samplers and LLL reduction. | withdrawn |
