# SuperInstance Packages

A unified reference for every installable package across the SuperInstance ecosystem.

> **Check the name before you install.** Some obvious names belong to other people:
>
> | Name | Registry | Whose it is | Ours |
> |---|---|---|---|
> | `pincher` | crates.io | an unrelated project | [`pincher-cli`](https://crates.io/crates/pincher-cli) |
> | `flux-core` | crates.io | an unrelated project | [`fluxvm`](https://crates.io/crates/fluxvm) |
> | `cuda-oxide` | crates.io | NVIDIA | [our copy](https://github.com/SuperInstance/cuda-oxide) of their repo |
> | `plato-sdk` | PyPI | another company | [the repo](https://github.com/SuperInstance/plato-sdk) |
> | `flux-runtime` | PyPI | an unrelated project | [`flux-vm`](https://pypi.org/project/flux-vm/) |
> | `superinstance` | npm | an unrelated project | the scope `@superinstance/` |
>
> [`scripts/packages.json`](scripts/packages.json) lists every name that is ours, and CI holds all our docs to it.

---

## Python (PyPI)

Published and available on [PyPI](https://pypi.org).

| Package | Version | Install | Description |
|---------|---------|---------|-------------|
| ✅ [superinstance](https://pypi.org/project/superinstance/) | `0.1.1` | `pip install superinstance` | Agents that keep their memory in text files you can read |
| ✅ [quilt-cell](https://pypi.org/project/quilt-cell/) | `0.6.1` | `pip install quilt-cell` | Quilt cells in Python |
| ✅ [flux-vm](https://pypi.org/project/flux-vm/) | `0.1.0` | `pip install flux-vm` | FLUX bytecode VM — assembler, compiler, runtime |
| ✅ [plato-core](https://pypi.org/project/plato-core/) | `0.2.0` | `pip install plato-core` | PLATO engine block protocol — room runtime, wire protocol |
| ✅ [si-exocortex](https://pypi.org/project/si-exocortex/) | `0.1.0` | `pip install si-exocortex` | Agent framework with conservation-law awareness |
| ✅ [conservation-enforcer](https://pypi.org/project/conservation-enforcer/) | `0.2.5` | `pip install conservation-enforcer` | FLUX bytecode conservation-law enforcement for LLM outputs |
| ✅ [flux-registry](https://pypi.org/project/flux-registry/) | `0.1.0` | `pip install flux-registry` | npm for agent policies — pre-compiled FLUX bytecode |
| ✅ [plato-torch](https://pypi.org/project/plato-torch/) | `0.5.0` | `pip install plato-torch` | PLATO self-training rooms — 21 AI training methods as grab-and-go rooms |
| ✅ [plato-config](https://pypi.org/project/plato-config/) | `0.1.0` | `pip install plato-config` | PLATO configuration — agent identity, room settings, fleet parameters |
| ✅ [plato-papers](https://pypi.org/project/plato-papers/) | `0.1.0` | `pip install plato-papers` | Research paper management — citation tracking, bibliography, knowledge graph |
| ✅ [plato-meta-tiles](https://pypi.org/project/plato-meta-tiles/) | `0.1.0` | `pip install plato-meta-tiles` | Meta-tiles for PLATO — tiles about tiles, enabling higher-order reasoning |
| ✅ [plato-fflearning](https://pypi.org/project/plato-fflearning/) | `0.1.0` | `pip install plato-fflearning` | Forward-Forward learning for PLATO — replacing backprop with positive/negative passes |
| ✅ [plato-attention-tracker](https://pypi.org/project/plato-attention-tracker/) | `0.1.0` | `pip install plato-attention-tracker` | Attention as a first-class resource in PLATO |
| ✅ [palaver-math](https://pypi.org/project/palaver-math/) | `0.1.0` | `pip install palaver-math` | Consensus mathematics from West African dialogue traditions |
| ✅ [cocapn](https://pypi.org/project/cocapn/) | `0.3.0` | `pip install cocapn` | FLUX constraint safety CLI and agent framework |

> **Note:** The name `exocortex` was already taken on PyPI by an unrelated project. We publish as `si-exocortex` (SuperInstance prefix).

---

## Rust (crates.io)

Published crates are available on [crates.io](https://crates.io/users/SuperInstance).

| Crate | Version | Install | Description |
|-------|---------|---------|-------------|
| ✅ [`quilt-cell`](https://crates.io/crates/quilt-cell) | `0.6.0` | `cargo add quilt-cell` | Quilt cells in Rust |
| ✅ [`fluxvm`](https://crates.io/crates/fluxvm) | `0.1.1` | `cargo add fluxvm` | FLUX bytecode runtime in Rust — register-based VM with assembler, A2A protocol |
| ✅ [`ternary-science`](https://crates.io/crates/ternary-science) | `0.1.1` | `cargo add ternary-science` | Negative Space Intelligence — GPU benchmarks, 5 conservation laws, scaling proofs |
| ✅ [`categorical-agents`](https://crates.io/crates/categorical-agents) | `0.1.0` | `cargo add categorical-agents` | Categorical formalization of agent capabilities — functors, monads, composition |
| ✅ [`constraint-theory-core`](https://crates.io/crates/constraint-theory-core) | `0.1.1` | `cargo add constraint-theory-core` | Deterministic manifold snapping with KD-tree indexing. Wait for 0.2.0 if you need the *nearest* point: 0.1.1 misses it for some inputs |
| ✅ [`ternary-types`](https://crates.io/crates/ternary-types) | `0.3.0` | `cargo add ternary-types` | Balanced ternary: the trit, vectors, matrices, 2-bit packing |
| ✅ [`silo-core`](https://crates.io/crates/silo-core) | `0.1.0` | `cargo add silo-core` | Pure Z₃ maths for balanced trits: algebra, geometry, analysis |
| ✅ [`pincher-core`](https://crates.io/crates/pincher-core) | `0.1.0` | `cargo add pincher-core` | Reflex engine, vector store and sandbox behind pincher |
| ✅ [`pincher-cli`](https://crates.io/crates/pincher-cli) | `0.1.0` | `cargo install --locked pincher-cli` | The `pincher` command. A reflex runs when asked for in the words it was taught |
| ✅ [`si-conservation-enforcer`](https://crates.io/crates/si-conservation-enforcer) | `0.1.1` | `cargo add si-conservation-enforcer` | Rust port — FLUX bytecode conservation-law enforcement for LLM outputs |
| ✅ [`si-exocortex`](https://crates.io/crates/si-exocortex) | `0.1.1` | `cargo add si-exocortex` | Rust port — agent framework with conservation-law awareness |
| 🚧 `si-flux-registry` | not yet published | Rust port — registry for agent policies, pre-compiled FLUX bytecode |
| ✅ [`si-plato-core`](https://crates.io/crates/si-plato-core) | `0.1.0` | `cargo add si-plato-core` | Rust port — PLATO engine block protocol, room runtime, wire protocol |
| ✅ [`flux-policy-tester`](https://crates.io/crates/flux-policy-tester) | `0.1.1` | `cargo add flux-policy-tester` | Rust port — policy testing and fuzzing framework for FLUX agent policies |

---

## JavaScript (npm)

| Package | Version | Status | Description |
|---------|---------|--------|-------------|
| ✅ [`@superinstance/quilt-core`](https://www.npmjs.com/package/@superinstance/quilt-core) | `0.3.3` | Published | The reactive cell engine |
| ✅ [`@superinstance/tminus-dispatcher`](https://www.npmjs.com/package/@superinstance/tminus-dispatcher) | `1.0.2` | Published | T-Minus Cue Dispatcher — temporal orchestration for multi-agent AI fleets |
| ✅ [`@superinstance/tminus-client`](https://www.npmjs.com/package/@superinstance/tminus-client) | `1.0.2` | Published | T-Minus Client SDK — Node.js client and CLI for the t-minus cue dispatcher protocol |
| 🚧 [`flux-js`](https://github.com/SuperInstance/flux-js) | not yet published | FLUX bytecode VM in JavaScript — repo + docs live, package pending |
| 🚧 `@cocapn/plato-client` | In development | PLATO room protocol client — Node + browser, zero dependencies |
| 🚧 `podiumjs` | In development | WebGPU-based alternative to Curtains.js — interactive planes and post-processing |
| 🚧 `plato-semantic-search` | In development | Semantic search client for PLATO |

---

## PHP (Packagist) — pending

| Package | Status | Description |
|---------|--------|-------------|
| 🚧 `superinstance/plato-client-php` | In development | PHP client library for PLATO room servers — submit tiles, query knowledge, manage rooms |

---

## Next-Horizon Projects (in development)

| Repo | Status | Tests | Description |
|------|--------|-------|-------------|
| plato-room-code-review *(internal)* | ✅ built | 87 | Automated code review as a PLATO room |
| [plato-room-security-audit](https://github.com/SuperInstance/plato-room-security-audit) | 🔨 building | — | Security audit room |
| [plato-room-deployment-approval](https://github.com/SuperInstance/plato-room-deployment-approval) | 🔨 building | — | Deployment gating room |
| [flux-policy-tester](https://github.com/SuperInstance/flux-policy-tester) | ✅ built | — | Policy testing and fuzzing framework |
| [flux-visual-editor](https://github.com/SuperInstance/flux-visual-editor) | ✅ built | — | Browser-based node editor for FLUX |

<details>
<summary><b>Show all in-development Rust crates (80+) →</b></summary>

### PLATO (Rust)

| Crate | Description | Status |
|-------|-------------|--------|
| `plato-engine` | High-performance PLATO tile engine — Rust replacement for Python server core | 🚧 |
| `plato-a2a` | Agent-to-Agent (A2A) wire protocol for OpenConstruct | 🚧 |
| `plato-cortex` | Cross-database mapping layer for Dual-DB JEPA perception-prediction | 🚧 |
| `plato-correlator` | Cross-sense fusion engine — fuses text shadows from multiple sense modules | 🚧 |
| `plato-embed` | Embedding utilities for PLATO tile similarity, clustering, and JEPA | 🚧 |
| `plato-explain` | Explainability for PLATO predictions — trace lineage through databases | 🚧 |
| `plato-event` | Event bus for PLATO nervous system publish/subscribe routing | 🚧 |
| `plato-fleet` | Fleet discovery and resource management for Plato multi-device AI system | 🚧 |
| `plato-filter` | Digital signal processing filters for PLATO tile streams | 🚧 |
| `plato-downsample` | Intelligent downsampling for PLATO tile streams with anomaly preservation | 🚧 |
| `plato-distill` | Progressive knowledge distillation tracking for PLATO rooms | 🚧 |
| `plato-diffusion` | Progressive distillation pipeline for PLATO room intelligence | 🚧 |
| `plato-correlate` | Cross-correlation and dependency detection for PLATO tile streams | 🚧 |
| `plato-coordination` | Cross-room fleet coordination for PLATO nervous system | 🚧 |
| `plato-contract` | Inter-agent contract negotiation and verification system | 🚧 |
| `plato-conserve` | Conservation law tracking for PLATO tile transformations | 🚧 |
| `plato-compress` | Lossless and lossy compression for PLATO tile data | 🚧 |
| `plato-capability` | Capability descriptors and negotiation for PLATO rooms and agents | 🚧 |
| `plato-backtest` | Backtesting framework for PLATO signal chain configurations | 🚧 |
| `plato-backprop` | Backpropagation-through-prompt tracking for PLATO nano models | 🚧 |
| `plato-autonomy` | Autonomy metrics and reporting for PLATO rooms | 🚧 |
| `plato-audio-jepa` | Audio JEPA for PLATO nervous system — room perception from microphones | 🚧 |
| `plato-anomaly` | Anomaly detection methods for PLATO tile streams | 🚧 |
| `plato-alert` | Alert management for PLATO — creation, routing, acknowledgment, escalation | 🚧 |
| `plato-forge-bridge` | Bridge between ForgeFlux tile decomposition pipeline and Plato agent rooms | 🚧 |

### Ternary Fleet (Rust)

| Crate | Description | Status |
|-------|-------------|--------|
| `ternary-types` | Central type hub — `Ternary`, `TritVector`, `TernaryMatrix`, packed encoding, Z₃ arithmetic | 🚧 |
| `ternary-tnn` | Ternary Neural Network layers — INT2 scaling, LUT matmul, NEON acceleration, STE | 🚧 |
| `ternary-watermark` | Ternary watermarking for neural model provenance — survives quantization | 🚧 |
| `ternary-room` | Recursive room-tensor architecture — every room is a cell, every cell is a room | 🚧 |
| `ternary-search-rs` | High-performance ternary vector search server | 🚧 |
| `ternary-zkp` | Zero-knowledge proofs over the ternary field GF(3) | 🚧 |
| `ternary-ring` | Ring and field structures — Z/3Z arithmetic, polynomial rings, GF(3ⁿ) extensions | 🚧 |
| `ternary-quantum` | Quantum-inspired computing — qutrits, ternary Pauli operators, QFT over Z/3Z | 🚧 |
| `ternary-sheaf` | Sheaf theory and cohomology in ternary space | 🚧 |
| `ternary-signals` | Signal processing — Fourier analysis, spectral density, frequency detection | 🚧 |
| `ternary-streaming` | Streaming processing — sliding windows, aggregation, pattern detection | 🚧 |
| `ternary-regex` | Pattern matching on ternary sequences — NFA, DFA, wildcard, minimization | 🚧 |
| `ternary-voting` | Voting and consensus mechanisms with ternary values | 🚧 |
| `ternary-quorum` | Distributed decision making with ternary voting and configurable thresholds | 🚧 |
| `ternary-routing` | Self-optimizing request routing with ternary feedback | 🚧 |
| `ternary-registry` | Service registry for GPU fleet — health-based ternary scoring, CRDT sync | 🚧 |
| `ternary-sandbox` | Safe sandbox for ternary agent experiments | 🚧 |
| `ternary-shipyard` | Construction and assembly of complex agent systems from declarative blueprints | 🚧 |
| `ternary-reef` | Coral reef ecosystem pattern for long-lived collective intelligence | 🚧 |
| `ternary-story` | Ternary narrative engine — stories where every choice has three paths | 🚧 |

### Research Libraries (Rust)

| Crate | Description | Status |
|-------|-------------|--------|
| `persistent-sheaf` | Persistent sheaf cohomology, cellular sheaf Laplacians, multi-modal data fusion | 🚧 |
| `witness-topology` | Topological data analysis for agent behavior verification | 🚧 |
| `witness-complex` | Witness complex construction — random, maxmin, k-means++ landmark selection | 🚧 |
| `tropical-algebra` | Tropical algebra (max-plus semiring) — spectral analysis, ReLU equivalence | 🚧 |
| `tropical-geometry` | Tropical geometry for neural network analysis | 🚧 |
| `tropical-attention` | Tropical attention — max-plus softmax, tropical transformer layers | 🚧 |
| `tropical-neural` | Tropical geometry for NN analysis — polynomial division, piecewise-linear | 🚧 |
| `optimal-transport-rs` | Optimal transport — Sinkhorn, Wasserstein distances, barycenters, JKO flows | 🚧 |
| `optimal-control` | Optimal control — LQR, bang-bang, HJB, Pontryagin's maximum principle | 🚧 |
| `particle-swarm` | Particle swarm optimization — multiple topologies, multi-objective | 🚧 |
| `pid-control` | Research-grade PID controller — anti-windup, bumpless transfer, auto-tuning | 🚧 |
| `wavelet-core` | Wavelet transforms — Haar, Daubechies D4, CWT, thresholding, denoising | 🚧 |
| `vector-clock-rs` | Vector clocks — Lamport timestamps, conflict detection, causal ordering | 🚧 |
| `treap-rs` | Treap — random priorities, split/merge, union, intersection, order statistics | 🚧 |
| `young-tableau-rs` | Young tableaux — Robinson-Schensted insertion, hook length formula | 🚧 |
| `yoneda` | Yoneda lemma and representable functors for agent systems | 🚧 |
| `penrose-lattice` | Penrose tilings as spectral graphs — Fibonacci substitution symmetry | 🚧 |
| `transfer-entropy` | Transfer entropy — detect information flow between time series | 🚧 |
| `thermodynamics` | Thermodynamics — ideal gas, Carnot cycle, entropy, heat engines | 🚧 |
| `thermal-equilibrium` | Thermal metaphor for multi-agent load balancing | 🚧 |
| `texture-synth` | Texture synthesis — Perlin noise, value noise, Worley noise, turbulence | 🚧 |
| `tiny-neural` | Tiny neural network library — from-scratch tensors, layers, backprop | 🚧 |
| `super-tiny-ecs` | Minimal archetype-based ECS — zero dependencies, zero unsafe, zero hot-path alloc | 🚧 |
| `tiny-agent-protocol` | Minimal HTTP protocol for microcontrollers — 256-byte frames | 🚧 |
| `tonnetz-constraints` | Constraint satisfaction through musical voice-leading | 🚧 |
| `tick-engine` | Temporal coordination — tick clock with BPM adaptation, swing, T-minus | 🚧 |
| `vibe-graph` | Directed graph with vibe diffusion — core abstraction for Grand Pattern | 🚧 |
| `neural-plato` | Fortran + Rust hybrid — sparse memory, Tucker decomposition, Eisenstein snap | 🚧 |

Browse all: `gh repo list SuperInstance --limit 5000 --json name --jq '.[].name' | grep '^ternary-'` — or [search on GitHub](https://github.com/SuperInstance?tab=repositories&q=ternary-)

</details>

---

## Ecosystem Map

| System | Repos | Languages | Description |
|--------|-------|-----------|-------------|
| **PLATO** | 128 | Python, Rust, JS, PHP | Multi-sensor AI nervous system — tile streams, rooms, agent coordination |
| **Ternary Fleet** | 355 | Rust | Balanced ternary {-1, 0, +1} computing — from types to neural nets to quantum analogues |
| **FLUX** | 3+ | Rust, Python, JS | Bytecode VM for agent execution — Fluid Language Universal eXecution |
| **Research Libraries** | 80+ | Rust, Python, C | Standalone algorithms — topology, algebra, control theory, signal processing |
| **OpenConstruct** | 20+ | Multi | Modular building system across languages |

---

## Legend

- ✅ **Published** — available on the registry, install works now
- 🔨 **Building** — actively under construction
- 🚧 **In development** — code exists in repo, not yet pushed to the registry

---

*Last updated: 2026-07-12 (Session 5 — Evening Wave) · Maintained by [SuperInstance](https://github.com/SuperInstance)*
