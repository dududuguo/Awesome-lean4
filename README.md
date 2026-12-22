<!-- Generated from highlights.json, topics.json and data/*.json with python code/awesome.py --readme -->
# Awesome Lean 4

[![MIT License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

**Browse Lean 4 libraries, benchmarks and formal proofs by [subject](#subjects).** Each entry links to a source snapshot and its Lean version. [Search by keyword or version](docs/usage.md#catalog) or [see how proofs use lemmas](docs/examples.md).

**501** projects · **482** repositories · **85** research areas · **139** declaration links · **26** usage examples · **27** Lean MCP servers

A repository can contain several Lean projects. The [catalog](catalog.json) counts each project directory once, even when it appears under several subjects.

[简体中文](README_zh.md) · [Lean MCP servers](#lean-mcp-servers) · [By team](docs/teams.md) · [Usage guide](docs/usage.md) · [Changelog](CHANGELOG.md) ([RSS feed](https://raw.githubusercontent.com/dududuguo/Awesome-lean4/main/feed.xml)) · [Add your project](CONTRIBUTING.md)

## 17 repositories added on 2026-12-20

- **[1 libraries and automation tools](docs/collections.md#libraries)** · [leansqlite](https://github.com/leanprover/leansqlite/tree/c492dde5ad4e572c638b8c752d7413d9c73253c1)

<details>
<summary>Browse 16 research projects by subject</summary>

| Subject | Research projects |
| --- | --- |
| [Number theory](docs/number-theory.md) | [RH and Dirichlet GRH, shortened edition of Alpöge’s Lean development](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207/grh) · [Alpöge–Anonymous–Claude proofs, deobfuscated reading edition](https://github.com/1337isnot1337/alpoge-lean-deobfuscated/tree/8e2ccc599a3c57fd94fcc6dfe50b3b353cc9c50a) · [Primes in progressions uniformly in the modulus (GRH)](https://github.com/anotb/grh-bridge-lean/tree/ab0e8163e21bc233c03754a61094256d8d1bb962) · [Lindelöf for Dirichlet L-functions (GRH)](https://github.com/markprizmic1-source/lindelof-grh-lean/tree/d8f3b6f06e7462ff68f4ef4a4bb251174a681e3c) · [Chowla correlations of all orders (GRH)](https://github.com/Vlado-V/ordinary-chowla/tree/eb022d3b81880c295389e55757edebb56e03eb8d) · [Chebyshev’s bias (GRH as input axioms)](https://github.com/ToukoUrsin/chebyshev-bias/tree/f3995eb837e1779b263407de8be5465353ffbbce) · [Character sums under GRH (input axiom)](https://github.com/ToukoUrsin/montgomery-vaughan/tree/c348fdfd088dea0dd1ca62eeeba4045d86dc668b) · [Prime expanders on (ℤ/qℤ)* (GRH as input axiom)](https://github.com/ToukoUrsin/jmv-expander/tree/23028dbd0f10ace67591a46f9650e7d609a9fd0e) · [One-level density for Maass forms](https://github.com/pachterlab/maass-density/tree/f02e1af5424a3e35efa02113d1f0b622aae70f68) |
| [Algebra and algebraic geometry](docs/algebra.md) | [Alpöge’s Jacobian conjecture counterexample](https://github.com/alerad/alpoge-lean/tree/b8eec94711a9b73151929b78cbd7cb999a008590) · [Jacobian counterexample over every field](https://github.com/deancureton/jacobian/tree/0d4a9212d874226ad81ce5a926becddfa94e6a88) |
| [Analysis and PDEs](docs/analysis.md) | [Unforced Navier–Stokes blow-up (Alpöge and Buckmaster)](https://github.com/tristanbuckmaster/navier-stokes/tree/ad53419de079eb8f95f60313473374624a348546/lean) |
| [Geometry and topology](docs/geometry.md) | [Exotic 4-sphere (claimed)](https://github.com/manolesc/ExoticFourSphere/tree/5845c7a2c1838138f1b73a862cb7225736977f77) |
| [Libraries and problem sets](docs/collections.md) | [Erdős problem #782 (ii)](https://github.com/max-otc/crx-erdos-782/tree/5963ea671c48632623a740ffb9e18551007b6729) · [Erdős problem #885](https://github.com/max-otc/crx-erdos-885/tree/ca54c7ea50fbadb27f6ada2d808367d736ee0b03) · [Bridges to Formal Conjectures](https://github.com/TWildberger/alpoge-fc-bridges/tree/9f3f637c26b9da9335105cc31890b44a1bc124fe) |

</details>

## Subjects

| Subject | Research areas |
| --- | --- |
| **Number theory** | [Primes and sieves](docs/number-theory.md#primes) · [Zeta and L-functions](docs/number-theory.md#zeta) · [Fermat’s last theorem](docs/number-theory.md#flt) · [Modular forms](docs/number-theory.md#modular-forms) · [Partitions and q-series](docs/number-theory.md#partitions) · [Number fields and class field theory](docs/number-theory.md#number-fields) · [Diophantine problems and arithmetic geometry](docs/number-theory.md#diophantine) · [Arithmetic functions and integer sequences](docs/number-theory.md#arithmetic) · [Irrationality and transcendence](docs/number-theory.md#irrationality) · [Exponential sums](docs/number-theory.md#exponential-sums) |
| **Algebra and algebraic geometry** | [Group theory](docs/algebra.md#groups) · [Rings and fields](docs/algebra.md#rings) · [Polynomials and computational algebra](docs/algebra.md#polynomial) · [Linear algebra and tensors](docs/algebra.md#linear) · [Lie theory and representations](docs/algebra.md#lie) · [Cluster algebras](docs/algebra.md#cluster) · [Schemes and cohomology](docs/algebra.md#schemes) · [Varieties and birational geometry](docs/algebra.md#birational) · [Derived categories and stability](docs/algebra.md#stability) |
| **Analysis and PDEs** | [Real analysis and calculus](docs/analysis.md#real) · [Complex analysis and series](docs/analysis.md#complex) · [Fourier analysis and inequalities](docs/analysis.md#fourier) · [Functional analysis and operators](docs/analysis.md#operators) · [Measure and ergodic theory](docs/analysis.md#measure) · [Interpolation and approximation](docs/analysis.md#interpolation) · [PDEs and regularity](docs/analysis.md#pde) · [Navier–Stokes and Euler](docs/analysis.md#fluids) |
| **Combinatorics and graphs** | [Additive combinatorics](docs/combinatorics.md#additive) · [Graphs and networks](docs/combinatorics.md#graph) · [Coloring and Ramsey theory](docs/combinatorics.md#coloring) · [Extremal combinatorics](docs/combinatorics.md#extremal) · [Enumeration and generating functions](docs/combinatorics.md#enumeration) · [Matroids and ordered sets](docs/combinatorics.md#matroids) · [Discrete geometry](docs/combinatorics.md#discrete-geometry) · [Boolean functions](docs/combinatorics.md#boolean) · [Combinatorial games and surreal numbers](docs/combinatorics.md#games) · [Discrete structures and sequences](docs/combinatorics.md#sequences) |
| **Geometry and topology** | [Euclidean geometry](docs/geometry.md#euclidean) · [Sphere packing and lattices](docs/geometry.md#packings) · [Convex bodies and polyhedra](docs/geometry.md#convex) · [Kakeya and geometric Ramsey theory](docs/geometry.md#incidence) · [Topology and homotopy](docs/geometry.md#topology) · [Manifolds and differential topology](docs/geometry.md#manifolds) |
| **Probability and statistics** | [Probability foundations](docs/probability.md#foundations) · [Concentration inequalities](docs/probability.md#concentration) · [Random matrices](docs/probability.md#random-matrices) · [Stochastic processes and calculus](docs/probability.md#processes) · [Random walks and Markov chains](docs/probability.md#markov) · [Limit theorems and extremes](docs/probability.md#limits) · [Statistics and inference](docs/probability.md#statistics) · [Information theory and privacy](docs/probability.md#information) · [Random algebraic structures](docs/probability.md#random-algebra) |
| **Machine learning** | [Statistical learning and generalization](docs/learning.md#learning-theory) · [Neural networks](docs/learning.md#networks) · [Reinforcement learning and control](docs/learning.md#rl) |
| **Optimization and applied mathematics** | [Convex and linear optimization](docs/applied.md#optimization) · [Sums of squares](docs/applied.md#sos) · [Numerical analysis and scientific computing](docs/applied.md#numerics) · [Economics and finance](docs/applied.md#economics) · [Game theory and social choice](docs/applied.md#game-theory) · [Engineering models](docs/applied.md#engineering) |
| **Logic and foundations** | [Set theory and cardinal arithmetic](docs/logic.md#sets) · [Mathematical logic and models](docs/logic.md#formal-logic) · [Incompleteness and arithmetic](docs/logic.md#incompleteness) · [Modal and provability logic](docs/logic.md#modal) · [Type theory and lambda calculus](docs/logic.md#types) · [Category theory](docs/logic.md#categories) · [Higher categories and homotopy](docs/logic.md#higher) · [Computability and program logic](docs/logic.md#semantics) |
| **Theoretical computer science** | [Algorithms and data structures](docs/computation.md#algorithms) · [Complexity and lower bounds](docs/computation.md#complexity) · [Automata and formal languages](docs/computation.md#automata) · [Cryptography](docs/computation.md#crypto) · [Proof systems and certificates](docs/computation.md#proof-systems) · [Distributed and concurrent systems](docs/computation.md#distributed) |
| **Mathematical physics** | [Quantum mechanics and foundations](docs/physics.md#quantum) · [Quantum information and many-body systems](docs/physics.md#quantum-information) · [Quantum algorithms and computing](docs/physics.md#quantum-computing) · [Field theory and gauge theory](docs/physics.md#qft) · [Mechanics and physical models](docs/physics.md#mechanics) |
| **Libraries and problem sets** | [General libraries](docs/collections.md#libraries) · [Research papers and collections](docs/collections.md#papers) · [Erdős problems](docs/collections.md#erdos) · [IMO and Putnam](docs/collections.md#competitions) · [Conjectures and benchmarks](docs/collections.md#benchmarks) |

## Lean MCP servers

Choose a server to open its repository or a task for [setup instructions and available tools](docs/mcp.md).

| Task | MCP servers |
| --- | --- |
| **[Find theorems and source](docs/mcp.md#search)** | [dududuguo/lean-local-search-mcp](https://github.com/dududuguo/lean-local-search-mcp) · [lean-explore/lean-explore](https://github.com/lean-explore/lean-explore) · [BeaconLight-Research/beaconlight-math-mcp](https://github.com/BeaconLight-Research/beaconlight-math-mcp) · [CriticalLine/lean-mathlib-docs-mcp](https://github.com/CriticalLine/lean-mathlib-docs-mcp) · [StatLean/Stoogle](https://github.com/StatLean/Stoogle) · [magicknight/lean-pathfinder](https://github.com/magicknight/lean-pathfinder) · [Archerkattri/mathlas](https://github.com/Archerkattri/mathlas) |
| **[Trace dependencies](docs/mcp.md#dependencies)** | [optsuite/lean-tools-mcp](https://github.com/optsuite/lean-tools-mcp) · [iiis-lean/lean-mcp-toolkit](https://github.com/iiis-lean/lean-mcp-toolkit) · [Knuckles-Team/lean-mcp](https://github.com/Knuckles-Team/lean-mcp) |
| **[Inspect goals and try tactics](docs/mcp.md#interactive)** | [oOo0oOo/lean-lsp-mcp](https://github.com/oOo0oOo/lean-lsp-mcp) · [leanprover/lean-beam](https://github.com/leanprover/lean-beam) · [epfl-lara/LeanProbe](https://github.com/epfl-lara/LeanProbe) · [jcreinhold/lean-host-mcp](https://github.com/jcreinhold/lean-host-mcp) · [r-irbe/lean4-lsp-mcp](https://github.com/r-irbe/lean4-lsp-mcp) · [RIvance/lean4-mcp](https://github.com/RIvance/lean4-mcp) · [richard-schmidt/LeanMCP](https://github.com/richard-schmidt/LeanMCP) |
| **[Check files and automate proofs](docs/mcp.md#automation)** | [padieul/lean-proof-auto-mcp](https://github.com/padieul/lean-proof-auto-mcp) · [Linyxus/lean4check](https://github.com/Linyxus/lean4check) · [HyoAkira/lean-mcp](https://github.com/HyoAkira/lean-mcp) |
| **[Notebooks and learning](docs/mcp.md#notebooks)** | [Verilean/xeus-lean](https://github.com/Verilean/xeus-lean) · [wxyshihxs/lean4-mcp](https://github.com/wxyshihxs/lean4-mcp) |
| **[Submit proof jobs](docs/mcp.md#remote)** | [AxiomMath/axle-mcp-server](https://github.com/AxiomMath/axle-mcp-server) · [Axiomatic-AI/ax-prover-base-mcp](https://github.com/Axiomatic-AI/ax-prover-base-mcp) · [sandraschi/leanforge-mcp](https://github.com/sandraschi/leanforge-mcp) |
| **[Aristotle adapters](docs/mcp.md#adapters)** | [gleachkr/aristotle-mcp](https://github.com/gleachkr/aristotle-mcp) · [septract/lean-aristotle-mcp](https://github.com/septract/lean-aristotle-mcp) |

## Teams

[Anthropic](docs/teams.md#anthropic) · [OpenAI](docs/teams.md#openai) · [Plasma AI](docs/teams.md#plasma-ai) · [Google DeepMind](docs/teams.md#google-deepmind) · [Axiom Math](docs/teams.md#axiom-math) · [Math Inc](docs/teams.md#math-inc) · [Project Numina](docs/teams.md#project-numina)
