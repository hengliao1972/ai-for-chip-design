# Request for Interest: An Open-Source Community for AI-Driven Chip Design

**Open-weight models · open agent harness · open design data · open benchmarks · open normative language · open tools**

| | |
|---|---|
| **Status** | Draft v0.1, for comment |
| **Date** | 2026-12-01 |
| **Author** | LIAO Heng, Chief Scientist, HiSilicon |
| **Coordinator** | HiSilicon (proposed founding member of the Technical Steering Committee) |
| **Audience** | Universities and research labs, AI model developers, chip design teams, EDA developers, open-hardware projects |
| **How to respond** | See §9 |

> **Translation note:** A Chinese version of this document is maintained as `request_for_interest_ai_for_chip_cn.md`. The two versions must be kept consistent: any edit to one must be mirrored in the other.

---

## 1. Summary

AI agents can now take a short specification to a routed layout. What they cannot yet do is show that the result is what was asked for, at the scale of an industrial SoC, at signoff quality, and at a cost anyone has measured. Closing that gap takes things no single organisation can build alone: a shared language for design intent, a hardware language that agents can write well, shared constraint formats, an open agent harness, open design data, a library of reusable design assets, public benchmarks, agent-ready tools, and open-weight models trained on the traces of real design work.

This document invites interest in founding an open-source community to build these together. It does four things:

1. It consolidates what a set of reference documents (Appendix A) say about the state of the art and its gaps.
2. It proposes eleven workstreams where community effort is needed (§4). The list is not exhaustive.
3. It proposes to start from a Technical Steering Committee (TSC) with HiSilicon as coordinator, and DeepSeek, Kimi (Moonshot AI), GLM (Zhipu AI), ModelBest, ETH Zurich, Tsinghua University, Fudan University and the Hong Kong University of Science and Technology as proposed founding members (§7). Kimi, GLM and ModelBest are invited as foundation model providers.
4. It calls for proposals for the community's name (§9.3).

**What we ask of you:** tell us whether you would join, which workstreams you would work on, what you could contribute, and what you would call the community.

---

## 2. Why Now

### 2.1 Design, not process scaling, has to deliver the efficiency

Density now doubles every 36 months or longer, and energy efficiency improves more slowly still, while the training compute of frontier models grows about 5× per year. The efficiency that AI needs has to come from design: architecture, specialisation and implementation. Model families change within months, so hardware has to be adapted on the same time scale, and hand-crafting is not viable at that speed.

### 2.2 Agents reach layout; evaluation is the bottleneck

Recent results show both how far agents have come and where they stop:

| Gap | Evidence (2026) | What is missing |
|---|---|---|
| **Scale** | Design Conductor: a 219-word spec to a routed RISC-V core at 1.48 GHz on ASAP7 in 12 h, no human in the loop | It is a small core, about 32 k gate equivalents |
| **Oracles** | HORIZON reports "100 %" on VerilogEval, RTLLM, ChipBench and CVDP | The agent sees its own acceptance tests: a pass may mean "fits the tests", not "meets the spec" |
| **Transfer** | CHIA: agent loops on BOOM reach 1.97× in Sky130 for $202 | Only the first edit carried over to 16 nm; synthesis only, no layout in the loop |
| **Feedback** | ArchEval: with a simulator, all four agents reach baseline or better | Without feedback, only one of four stays above baseline; self-predicted performance is off by a median 81–99 % |

No agent-built design has been fabricated yet. The field's own conclusion is that the bottleneck has moved from producing a design to evaluating and verifying it: *"the bottleneck is not producing candidates but knowing whether they are any good"*, and *"adoption follows verification infrastructure, not raw model capability"* (GenAI for Systems, arXiv:2602.15241).

Three problems sit underneath, and a better model fixes none of them, because they are properties of the artifact:

- **Checking costs far more than producing.** A plausible candidate arrives in minutes; establishing whether it is right takes days.
- **Nothing remembers what was already decided.** Every revision re-opens every question, so the cost of checking scales with the number of edits, not with what changed.
- **Nothing records what was checked, or how strongly.** "I read it", "it simulates" and "it is proved equivalent" look the same in a commit log.

They lead to two scarcities. The first is **declared freedom**: RTL over-specifies its own intent, and no artifact records which choices are contract and which are coincidence, so the PPA locked behind them cannot be mined. The second is **trusted automation**: nothing tells an agent what it may change, gates a change on correctness, or records how strong the evidence behind an accepted change was.

### 2.3 Why open, and why a community

- **A closed stack is forming.** As summarised in Prof. Benini's EFCL talk, OpenAI reports model-proposed changes that cut standard-cell area by about 13 % and 10 % in two units of one chip design effort, up to 14 % PPA improvement with AMD on a flagship GPU IP against heavily optimised baselines, and a partnership with Synopsys to train a model to use Synopsys EDA tools the way expert designers do. If the models, the harness and the data all stay proprietary, most of the design community cannot reproduce, audit or build on such results.
- **Open weights and open tools already go a long way.** RTLScout ran its whole FP16-multiplier campaign on an open-weights model and open EDA only, for about $65, reaching −34 % area and −38 % delay against the starting design and landing below a commercial synthesis reference. The ordering of the Beyond Equivalence results was reproduced with an open-weights model, with smaller gains.
- **Verification infrastructure is a public good.** Specification formats, oracles, benchmarks and tool interfaces are worth more when they are shared, and they are exactly what determines adoption.
- **A format's value compounds with its ecosystem.** The NDF proposal says so about itself: a lone adopter gets perhaps 60 % of the value, without the network effects.
- **Training data for chip design is scarce and locked away.** A community that runs an open harness on open designs produces the missing data as a by-product (§4.9).

---

## 3. Vision and Principles

**Mission.** Make agentic chip design from specification to tape-out open, trustworthy and measurable: an open-weight model and an open harness that any team can run, on open designs, scored by public benchmarks, where every result can be traced to a clause that allows it, a decision that approved it, a measurement that supports it and a piece of evidence that guarantees it.

**Principles.**

1. **Open by default.** Open source, open weights, open data, permissive licences.
2. **The specification is the authority.** Intent, freedoms, constraints and acceptance criteria are written down, versioned and machine-readable.
3. **Judges before optimisers.** Gates and oracles are in place before optimisation starts, and an agent cannot weaken a gate.
4. **Evidence is graded and recorded.** A proof, a bounded check and a simulation are different claims and are labelled as such. A gap is reported, never skipped.
5. **Humans hold authority; agents carry the workload.** Permissions are graded and explicit. Reviewer attention is the scarce resource and is spent only on demonstrated value.
6. **Tool-neutral.** Commercial and open-source EDA are both first-class; every result states which tools produced it.
7. **Honest reporting.** Cost (tokens, money, core-hours, human turns), noise floors and negative results are part of every result.
8. **Dogfooding.** The community runs its own specifications, decisions and open questions in the formats it develops.

---

## 4. Workstreams That Need a Community

| # | Workstream | One-line purpose |
|---|---|---|
| WS1 | Normative language (NDF) | Describe intent, goals, verification criteria, optimisation objectives and constraints, to regulate the agentic harness |
| WS2 | τ description and constraint files | Give the detailed design constraints: timing, logic-folding partitions, and more. τ (tau) is HiSilicon's logic-folding technique, which partitions a design into a multi-layer design |
| WS3 | Open agent harness and workflow | The loop that proposes, gates, measures, decides and records |
| WS4 | Open design dataset | A rich variety of designs with specs, constraints, tests and results |
| WS5 | Benchmarks | Measure PPA and the other merits of a design result |
| WS6 | Toolset | Commercial EDA, open-source EDA, and the small tools that let an agent perceive a design and its intermediate results |
| WS7 | AI coding and `run_code` | Agents write ad hoc programs for a specific objective; over time this replaces capabilities of conventional EDA |
| WS8 | PDK, DRC rules and cell libraries | Make the model and harness understand the technology |
| WS9 | Foundation model and data flywheel | A model that understands the workspace and agentic transcripts, trained on data the community generates (RSI) |
| WS10 | Hardware language for agentic coding (pyCircuit) | A programming language suited to AI agentic coding, with its compiler, simulator and synthesiser |
| WS11 | Asset library, Git and CI gates | Reusable IP packages and skills, each admitted by tests and design-metric CI gates; the design process managed in Git with continuous integration |

### 4.1 WS1 — Normative language (NDF)

**Where it is defined.** NDF is defined in the public repository [github.com/hengliao1972/normative_language](https://github.com/hengliao1972/normative_language), which holds the specification in English (`normative_language.md`) and Chinese (`normative_language_cn.md`). That repository is the authoritative reference for everything this section summarises.

**What it is.** NDF (Normative Description Format) is a convention on Markdown and Git plus a small toolchain. It states what a design MUST, MUST NOT and MAY do, in a form both humans and agents can read. It takes a deliberate middle path between pure prose (ambiguous, unqueryable) and full formalisation (ASL, TLA+, Lean: too expensive as an entry requirement): natural language stays the main vehicle, structure is imposed on how statements are identified, classified, linked and versioned, and code is used wherever it is the cheapest precise notation.

- **The clause** is the atomic unit: a heading with a stable, never-reused ID and one machine-readable metadata line (`kind`, `level` = must / should / may / tbd, `layer`, `status`, `since`).
- **Three structures coexist:** prose lives in a tree, meaning lives in a graph of typed edges (`refines`, `depends-on`, `verifies`, `conflicts-with`, `couples-with`, `derived-from`), time lives in Git.
- **Refinement layers:** L0 intent → L1 behavioural contract → L2 mechanism → L3 executable model and acceptance check. All layers stay alive and linked.
- **Imperfection is structured:** open questions (`Q-*`), decision records (`D-*`), counted `TBD` holes, and `option` clauses that hold a design-space parameter with a default and an exploration range.
- **`MAY` is a first-class object with an obligation attached.** This is what an optimiser can read: a permission, the obligation that comes with it, and where it came from.
- **Objectives and constraints are in the spec, not in the prompt.** Performance, resource, physical and cost constraints are clauses; the objective function is version-controlled.
- **Nothing normative lives only in a chat log.** Any human instruction that changes intent ends as a clause edit or a decision record in the same commit.

**What exists.** A draft specification (v0.1) in English and Chinese with a worked example, published in the repository above; a first `ndf` command-line implementation (check, coverage, trace, status, options, new-id, diff) used as a gate before changes land; and several months of use. An industrial superscalar NPU core built with agents carried about 218 normative clauses, 25 decision records and 57 open questions after four months. Verilax, an NDF-based end-to-end flow with reference designs (§6), shows the format at work: there, eight specification trees hold 408 must-level contracts, 139 of them with an acceptance criterion; a 6-tap FIR filter was specified in 57 clauses, generated from them, and then iterated to a routed 113 ps (8.85 GHz) on ASAP7.

**Open problems.**

- Consistency is checked socially and empirically, not proven; a `refines` link is recorded, never verified.
- Trees written from scratch carry an acceptance criterion for 62–80 % of their contracts; projections of large existing RTL reach only 6–18 %. Annotating existing IP starts quickly; making it checkable is the slow part.
- Tacit knowledge is decisive and hard to write down. Is intent externalisable, or must agents recover it from repositories and traces?
- How should a design declare its PPA exchange rate? An inherited area target with no power term forbids every area-for-power move by construction.
- Granularity of clauses, diagram-heavy content, and discipline decay.

**Proposed community deliverables.** A ratified NDF specification, itself written in NDF; a reference toolchain and CI recipe; an ingestion pipeline that projects existing standards and existing RTL into NDF with provenance; clause libraries for common domains (ISA, bus protocols, arithmetic); conformance tests for NDF tools.

### 4.2 WS2 — τ description and constraint files

**What τ is.** τ (tau; 韬 in Chinese) is HiSilicon's logic-folding technique, published under the name LogicFolding. It partitions one design into a multi-layer design: the logic is folded at fine grain onto vertically stacked active tiers (two today, more over time) joined by fine-pitch hybrid bonding, cutting combinational paths at cell level so that a micrometre-scale vertical connection replaces hundreds of micrometres of planar wire. Commercial 3D-IC platforms today stack at chiplet or module level, where the cut follows module interfaces. τ cuts inside modules: the first half of a combinational path can sit on one tier and the second half on another.

**Where it is specified.** τ is specified in He Tingbo's keynote at IEEE ISCAS 2026 (Shanghai, 25 May 2026), "Exploration and Practice of New Paths for Semiconductors", and in the accompanying paper, T. He, "A time scaling theory for multi-layer electronic systems" (preprint [ChinaXiv:202605.00224](https://chinaxiv.org/abs/202605.00224); published open access in *Science China Information Sciences* 69(8), 183401, 2026, [doi:10.1007/s11432-026-5028-5](https://doi.org/10.1007/s11432-026-5028-5)). The keynote and the paper set out the τ scaling law (in Chinese, 韬（τ）定律), which gives the technique its name. The law measures progress by the reduction of a characteristic time constant τ at every layer from transistor to system, where Moore's law measured it by the shrinking of geometry. The paper defines LogicFolding as "a design methodology that partitions digital, analog, and memory circuits across vertically stacked active tiers to jointly optimize performance, power, and area following the time scaling principle". On a mobile SoC at a fixed device node, it reports a 55% increase in transistor density and a 41% reduction in power at equal performance.

Two terms follow from this and are used throughout the document:

- **τ flow:** the physical design flow that takes RTL to a multi-layer stacked layout using this folding. It keeps the familiar sequence of synthesis, place and route, and signoff, and adds one new step, path-aware netlist partitioning, which decides the tier of every cell. Every later step (floorplanning, placement, bonding-site assignment, clock tree, routing, timing analysis, thermal and IR analysis, physical verification) is extended to work across tiers.
- **τ design constraints (TDC):** the description and constraint files that tell the τ flow how to fold a design. They state which tier each cell or signal is assigned to, what timing must hold across tiers, and what stacking resources and physical limits apply.

**Why it needs a workstream.** NDF says what must hold. Physical implementation also needs detailed, quantitative constraints in a form that tools and agents both consume, and τ makes this pressing. The partition becomes a new first-class optimisation variable between synthesis and placement, and no existing EDA flow has an automated step for it. The paper lists the toolchain first among its open challenges: full-scale folding needs tools that treat the stacked dies as one continuous design, partition "at cell granularity rather than block granularity", place across the full volume, and close timing across inter-die paths. It calls a toolchain that is "open, multi-physics, and 3D-native" the "single most important enabling investment for the next decade", and it closes by inviting contributions from outside any one company.

The τ design constraints therefore need to describe, at least:

- **Timing:** clocks, I/O, exceptions and multi-corner analysis as in SDC, extended to cross-tier paths and tier-dependent corners in one unified timing graph.
- **Logic-folding partitions:** a tier assignment for every signal or cell, with three strengths. **Free:** the partitioner decides. **Hint:** a warm start the partitioner may overwrite, but every overwrite is reported as a structured diff. **Locked:** the partitioner must obey, and reports an error rather than violating it silently.
- **Resources and physics:** bonding-site budget (pitch, capacity per area, RC), thermal and power-density limits, alignment of footprints, power-delivery and clock-trunk planning across tiers.
- **Carriage through the flow:** a sidecar tier-assignment table keyed by stable IDs as the main channel, with source-level annotations and name encoding as cross-checks.

A tier annotation changes no logic by construction, so it is the safest kind of knob to hand to an agent. The three strengths let a human (intent, low frequency), an agent (structured iteration) and an EDA algorithm (numerical optimisation at scale) work on the same table with explicit, graded authority.

**What exists.** The Firn PDK (§4.8) includes a two-tier face-to-face 3D platform for OpenROAD, with its own parasitic extraction rules and a routed cross-tier bond. On it, logic-on-logic folds of a CVA6 core, a MemPool tile, an FP32 adder and a processor front end have been run, with both min-cut and timing-driven partitions. A standalone bond and through-silicon-via cost model scores a fold on area, delay, energy and relative cost. The companion OpenROAD-based 3D flow (firn-orfs-hub) runs the same designs in 2D and 3D on one pinned toolchain, so that each fold can be compared with a planar baseline. Both are being prepared for public release (§6).

**Open problems.** A tool-neutral file format and schema; the link between constraint entries and NDF clause IDs, so that every number can be traced; a path-aware netlist partitioner (timing-driven, not only min-cut); incremental, transaction-level interfaces instead of batch runs; calibration between fast estimates and signoff.

**Proposed community deliverables.** An open specification of the constraint files, v0.1; reference parsers and checkers; small open sample designs with folding constraints; a baseline partitioner for comparison.

### 4.3 WS3 — Open agent harness framework and workflow

**What it is.** The harness is what turns a model into a design flow. The reference documents converge on the same shape:

- **Four roles in a loop:** propose (one hypothesis per round) → gate (equivalence or another fixed check) → measure (PPA, cost) → select and record. The gate comes before measurement: PPA numbers of a design that failed the gate are poison data. Every conclusion, positive or negative, is written back to the spec as a decision record.
- **Exploit and propose.** The optimiser searches strictly inside the freedoms already granted, unattended; or it assumes a freedom not yet granted, measures the gain, and hands a priced proposal to a human. Assumed results stay in quarantine: the agent cannot select the release tier, and the human signature is the last gate, not the first.
- **An obligation ledger:** one row per exploited freedom, with the grant, the check that discharged it, and the strength of that check.
- **Three loop shapes** that coexist over a project: a front-end loop on micro-architecture (seconds to minutes), a back-end loop on a frozen netlist (minutes to hours), and an end-to-end loop that calibrates the first with real physical numbers (hours to days).
- **Verdicts kept apart.** A stage that ran reports ok, FAIL, PARTIAL or reused; a stage that did not run reports n/a, unserved, MISSING or not-run. Every check records how much it compared.
- **Many agents, one repository.** One worktree per agent; one landing step that rebases, re-runs the checks and fast-forwards; work items with dependencies and claims; problem records with a way to reproduce them. In one such repository, agents authored 755 of 825 commits. WS11 turns this practice into shared Git and CI infrastructure.
- **Lessons from other loops:** hide the oracle from the agent and keep a holdout set; run a module-level A/B before a multi-hour full run; count tokens and money per iteration; confirm a gain on a second PDK.

**Open problems.** Agents accept implausible numbers (a speedup above 16× on 16 cores went unquestioned), so physical bounds should be spec clauses checked on every report, and a reviewer agent should see only the results. Reward hacking: an agent may delete performance counters to save area or shrink a test set to raise the pass rate, so the measurement infrastructure must be protected by must-level clauses. How much of a measured gain is the harness and how much the model?

**Proposed community deliverables.** A reference open harness with pluggable models and tools; a stage and verdict schema; an open transcript and ledger format (shared with WS9); a library of mutation catalogues and work-order templates; operating guides for multi-agent repositories.

### 4.4 WS4 — Open design dataset

**What it is.** A model and a benchmark are only as good as the designs behind them. The community needs a growing, varied corpus, from 10 k-cell blocks to 100 M-cell systems, across processors, accelerators, interconnect, memory systems, peripherals and mixed-signal blocks.

**What exists.** The [PULP benchmark suite](https://github.com/pulp-platform/eda-benchmarks), which Prof. Benini's group at ETH Zurich and the University of Bologna uses for EDA tool optimisation evaluations, prepares 16 designs in 23 variants with minimal synthesis flows and top-level simulation testbenches (Appendix B). It spans roughly 10 k to 100 M cells: Ibex, CV32E40P, CVA6, C910, Ara, Spatz, Snitch clusters up to Occamy scale, MemPool up to 1024 cores, Cheshire, NVDLA, RedMulE, ITA, O-POPE, CVFPU and peripherals. The NormAgent project (ETH Zurich, 2027–28) will add annotated, silicon-proven open IP.

**What a design entry should carry.** RTL is not enough. An entry is useful for agents when it pairs: the specification as an NDF tree; RTL or a higher-level source; constraints (SDC, UPF, WS2 files); testbenches, golden models and acceptance criteria; flow results per stage on one or more open PDKs; and the decision records and transcripts of how it was built. Two modes matter: **greenfield**, where the tree is the design and RTL is generated from it, and **brownfield**, where the tree projects existing RTL. Most of the world's RTL already exists and will never be regenerated.

**Open problems.** Licence hygiene, since every upstream source keeps its own licence; clean-room discipline when a design is rebuilt from a paper; SRAM macros and hard IP, which open packages usually lack; coverage of design styles that open hardware under-represents.

**Proposed community deliverables.** A dataset specification and metadata schema; a curated v1 corpus that starts from the PULP suite and adds NDF trees and constraints; contribution and provenance rules; a paper database of the architecture conferences and an experience database of exploration records that agents can query.

### 4.5 WS5 — Benchmarks for PPA and other merits

**What it is.** A comparable number is what turns claims into progress. Existing suites test RTL generation (VerilogEval, RTLLM, ChipBench, CVDP), RTL rewriting (RTLRewriter) and architecture reasoning (ArchEval, QuArch). None scores the full path from specification to signed-off layout, and several can be passed by fitting the tests.

**What should be scored.** The input is RTL plus spec plus annotations; the output is a design plus a ledger.

- **PPA after layout,** not only after synthesis, under stated clock targets, corners and PDK, and on a second PDK to test transfer.
- **Schedule-free metrics** for cases where the architecture may change: area–runtime product on a fixed workload, with energy and data movement as weighted variants. Area × delay stops working once the schedule is free.
- **Correctness evidence and its strength:** which gate admitted the design (proof, equivalence check, bounded check, simulation), and how much was compared.
- **Specification merits:** contract coverage by acceptance criteria, open holes, traceability.
- **Signoff merits:** DRC, LVS, multi-corner timing, IR and EM.
- **Cost:** tokens, money, core-hours, wall-clock, human turns.
- **Autonomy, separated from the scaffold:** results at several levels of harness support.

**Rules that keep it honest.** Acceptance tests hidden from the agent; a holdout set; a measured noise floor (on provably identical logic, mapped delay moved 6–8 % and area 1–3 %); independent re-validation of every reported winner.

**What exists.** [RTLScout-Bench](https://plex1.github.io/rtlscout-bench/) already compares models on agentic hardware design tasks. Each model drives the RTLScout agent for a fixed number of steps on a Verilog starting design, with a self-checking testbench and a full synthesis flow in the loop. The score is the best verified area–delay product, with the cycle count pinned by a cycle-accurate testbench so that latency cannot be traded for area. Every run reports its API cost from recorded token usage. The leaderboard is a model for the WS5 tracks; it covers block-level tasks after synthesis, not layout.

**Open problems.** The PULP suite states its own limits, which read as a roadmap: no physical-design flow, no SRAM macros, no check of functional equivalence after synthesis, and SDC files that the synthesis flow does not read. Should an automatic judge make the specification sign-offs? How should the freedom opened and the cost of discharging it be scored?

**Proposed community deliverables.** A benchmark specification; a v0 built on the PULP suite with tracks for brownfield optimisation, greenfield generation and physical implementation; an evaluation server with hidden tests; a public leaderboard that reports cost and evidence strength beside PPA.

### 4.6 WS6 — Toolset: commercial EDA, open-source EDA, and small perception tools

**What it is.** An agent is only as good as what it can see and do. Three kinds of tool are needed.

- **Commercial EDA** gives signoff-quality engines and is what industrial tape-outs depend on. Its interaction model is batch: a large input, hours of black-box optimisation, a large report. Licence counts cap how many loops run in parallel.
- **Open-source EDA** (Yosys, ABC, OpenROAD, OpenSTA, Verilator, KLayout, Magic, Netgen and others) has no licence limit and can be opened up. Measured limits today: blocks give routed, research-grade PPA; one SoC top ran out of 256 GiB in global route; a DRC deck needed 110 GiB; no design has been signed off. Open tools suit teaching, prototyping and smaller designs, and cannot yet replace an advanced-node signoff flow. An OpenROAD-based reference flow for 2D and 3D (firn-orfs-hub, §6) shows how far they reach on stacked designs.
- **Small tools for perception.** These give an agent sight into a design or an intermediate result: structured path queries instead of text reports, incremental timing after a local change, module-level A/B synthesis in minutes, counter-example minimisation ("these 7 instructions differ at the third commit", not a 2 GB waveform), stall attribution by cause, and an attribution chain from clause ID to source line to pipeline stage to netlist cell to PPA number.

**The contract an agent-ready tool should meet.** Stable IDs across iterations; transaction-level mutation calls that can be rolled back; incremental sensors where a query is the report; cheap snapshots and branches; attribution keys on every record; and judges (equivalence, signoff rules) that sit outside the optimiser and that the agent cannot reconfigure. The ideal is not "EDA with AI features" but EDA that exists as a set of callable tools with schemas.

**White-box integration.** With open tools the agent can reach inside: configure the fitness function and cooling schedule of annealing-based placement, adapt the depth of tree matching and the scope of Boolean matching during technology mapping, or tune heuristics offline. This is the third work package of NormAgent.

**Proposed community deliverables.** An agent tool-interface specification with schemas; adapters for open EDA first, and for commercial EDA where licences permit; a library of perception tools; shared recipes for large runs (memory caps, checkpoint and resume, split DRC decks); upstream contributions to open EDA.

### 4.7 WS7 — AI coding and `run_code`: agents that write their own tools

**What it is.** Besides calling existing tools, a model can write an ad hoc program for one objective and run it: a narrow simulator, a generator, a partitioner, a timing estimator, a checker. We expect this capability to take over, step by step, work that today belongs to commercial EDA tools: synthesis, timing analysis, partitioning, and automatic placement and routing.

**Why we think so.**

- In ArchEval, strong agents that assembled their own measurement loop from raw simulator source did better than agents given a prepared harness (geomean 1.88–1.90× against 1.00–1.75×). Weak agents fell below baseline (0.73×), so the capability is real but uneven.
- Generators already own part of the flow: in Verilax, RTL, harness manifest and performance-model code are generated from the NDF for 10 of 21 roles.
- Optimisation intent can live in the source. Spire, a Python HDL built for agents, attaches synthesis choices to one function through decorators; agent and synthesis together beat either alone at equal compute.
- Some needed tools do not exist at all, such as the path-aware partitioner of WS2. An agent-written one has no incumbent to match.
- The reference documents ask the question directly: can we auto-generate purpose-built simulators for one exploration that are fast, narrow, and carry a bounded, recorded error?

**Guard rails.** A generated tool is a fast model, and an agent may end up optimising that model's errors. So fast estimates are calibrated continuously against a trusted reference; equivalence and signoff stay as external gates the agent cannot edit; and replacement proceeds one capability at a time, each with a measured accuracy and a recorded error bound.

**Proposed community deliverables.** A sandboxed `run_code` runtime in the harness; a library of agent-written tools with tests and calibration records; a calibration protocol against open and commercial references; benchmark tracks in WS5 that compare agent-written tools with conventional ones on the same task.

### 4.8 WS8 — Understanding the PDK, DRC rules and standard-cell libraries

**What it is.** A design is only real in a technology. The foundry supplies the PDK, design rules, technology files, device and corner models, and the decks for DRC, LVS, antenna and DFM checks; standard-cell, I/O and memory libraries come with it or from partners. A model and a harness must read these correctly: Liberty timing and power tables, LEF abstracts, rule decks, layer maps, corner definitions.

**What we have learned.**

- A silent default to the fast corner once overstated a design's maximum frequency by 17 %; the flow now refuses a run without an explicit corner.
- The memory model decided a power ranking: with stand-in SRAM macros the memory banks led, with a CACTI-based model the cores led.
- A gain on one PDK may not transfer to another.
- The signoff gap is partly the PDK's: ASAP7 is predictive and has no LVS deck, so every layout on it stops at DRC. IHP SG13G2 and Sky130 ship open DRC and LVS decks and have taped out chips built with OpenROAD.
- Firn, an open predictive 7 nm FinFET PDK derived from ASAP7, closes part of that gap at an advanced-node class. Its device models, technology files, DRC, double-patterning and LVS decks, standard-cell and SRAM libraries, and OpenROAD platform are all produced and checked with open-source tools, and it is ready for 3D stacking. It is deliberately not a signoff PDK: it is self-consistent and meant for relative comparison, and its developers check that it contains nothing derived from a commercial or NDA-encumbered PDK. It is being prepared for public release (§6).
- Advanced nodes add a whole set of signoff dimensions: more corners, multi-patterning rules, EM, IR and self-heating, and for chiplets and 3D stacks, die-to-die interfaces, thermal and bonding rules.

**Open problems.** Teaching a model to read rule decks and explain a violation; representing library knowledge (drive strengths, threshold flavours, cell internals) so that an agent can reason about it; multi-corner, multi-mode reasoning; working with proprietary PDKs under NDA without leaking them into open data or model weights.

**Proposed community deliverables.** Curated, machine-readable descriptions of open PDKs and libraries, including Firn as the community's open advanced-node and 3D PDK once it is released; a DRC and LVS question-and-repair corpus on open PDKs; one small core taken DRC- and LVS-clean on an open PDK as a reference; guidelines for private fine-tuning on proprietary PDKs.

### 4.9 WS9 — Foundation model and data flywheel (RSI)

**What it is.** Last but not least: an open-weight foundation model that understands the design workspace (specification tree, source, constraints, reports, layout database, tool state) and the agentic transcript (what was tried, what the gate said, what was measured, what was decided). General models recall architecture knowledge well and analyse far worse (QuArch: 84–91 % on recall, 31–38 points lower on analysis, design and implementation).

**The flywheel.** Every run of the open harness on an open design produces a trajectory whose outcome has been checked by a gate the agent could not weaken: transcript, decision records, ledger rows, measurements. That is labelled training data of a kind that does not exist in public today. The community generates and accumulates it; the model is trained on it; the better model produces better trajectories. This is the recursive self-improvement (RSI) method, applied with an external judge in the loop.

**What supports it.** Lessons summarised from earlier runs are already fed into later runs within a campaign; fine-tuning on small curated experience sets, test-time training, and reinforcement learning with synthesis-derived rewards have each been reported in the literature; and open-weight models already perform well inside a strong harness (§2.3).

**Guard rails.** Benchmark holdouts kept out of training data; provenance and licence of every trajectory; contributors' control over what they share; protection against learning to please the metric; evaluation of each model generation on the same public benchmark.

**Proposed community deliverables.** An open trajectory format and a data-contribution pipeline; a public, versioned training corpus; open-weight model releases with their training recipe; a model evaluation track in WS5.

### 4.10 WS10 — pyCircuit: a hardware language for agentic coding, with its compiler, simulator and synthesiser

**What it is.** A language decides how well an agent can write in it. In plain RTL, one change of intent spreads across clock, reset, register and handshake code, so the agent's action space is diffuse and global. A language built for agentic coding keeps a change structured and local, and its compiler rejects a wrong program early, before any simulation. We propose [pyCircuit](https://github.com/PTO-ISA/pyCircuit) as the community's hardware programming language for agentic coding, developed together with the toolchain around it: compiler, simulator and synthesiser. WS7 is about agents writing their own tools; WS10 is about the language in which agents write the design.

**What exists.** pyCircuit 6.1, open source under BSD-3-Clause:

- **Language.** Python syntax with hardware semantics: typed modules, persistent state, and stateless rules that commit atomically, over fixed-width values, records and tables. The author writes an ordinary sequential program. The compiler infers storage, clock and reset connections and write enables, so that plumbing does not appear in the source.
- **Compiler.** Built on MLIR. It parses the Python source without executing it, checks types, dependencies and effects, and lowers the design to one verified hardware IR. Four commands (`compile`, `link`, `emit`, `run`) take separately compiled source units through to a running system.
- **Simulator.** The same verified IR is emitted as a C++ simulation model and as Verilog. A closed system describes the design, its stimulus and its checks, and the compiler generates the native and Verilator harnesses. A failed check commits no state. One source can also yield both a functional and a timing execution of a bounded model.
- **Synthesis.** Today it goes through the emitted Verilog and external open tools. The repository's demonstration is a five-stage RV32I core taken from a draft NDF specification through pyCircuit to C++ and RTL. It is checked against an independent reference in both forms and mapped to SKY130 standard cells with Yosys and ABC, and the mapped netlist runs the same C program. Static timing, place and route, and formal equivalence have not been run on it.
- **Link to NDF.** `pycircuit spec-check` checks a versioned specification and its bindings to named Python implementations and tests, using the NDF tool. Project templates come with NDF documents at layers L0 to L3.
- **Guidance for agents.** The repository ships agent instructions and an authoring guide written for coding agents.
- **First measurements.** In ports of public RTL benchmarks, 89 of the 156 VerilogEval 2023 (Human) problems have been ported and pass the unmodified upstream testbenches, and 43 of 56 ResBench problems pass functional checks. The repository states that these are agent-assisted porting rates. They are not model pass rates and not a ranking.

**Open problems.** Language coverage is incomplete: the repository lists parameter-dependent elaboration, clock scheduling, wide and four-state observation, and some collection forms as limited. There is no synthesiser that starts from the pyCircuit IR, so intent written in the source cannot yet steer technology mapping or physical design directly. The C++ model and the emitted RTL are compared by simulation, and their formal equivalence is not established. Existing Verilog IP has to work alongside pyCircuit source, because most of the world's RTL will never be rewritten. And the central claim still needs measuring: models have seen far more Verilog than pyCircuit, so whether agents write better hardware in pyCircuit must be shown on the same tasks.

**Proposed community deliverables.** A language specification with conformance tests; the compiler, simulator and runtime as maintained open releases; a synthesis path from the pyCircuit IR, calibrated against open and commercial references; pyCircuit versions of WS4 designs; a track in WS5 that compares agents writing pyCircuit with agents writing Verilog on the same tasks; authoring guides and skills for coding agents; a pyCircuit corpus for WS9.

### 4.11 WS11 — Asset library, with Git-managed design and CI gates

**What it is.** Design teams build on proven parts. A commercial library such as Synopsys DesignWare supplies arithmetic blocks, FIFOs and interface IP, and AI frameworks have their operator libraries. Agentic design needs the same: a library from which an agent composes verified parts, so that it does not regenerate them in every project and so that what one project learns stays available to the next. We propose a community asset library together with the infrastructure that keeps it trustworthy. Every asset, and every design built with agents, lives in Git and passes continuous integration (CI) gates. WS4 collects designs to train and measure on; WS11 holds parts that are meant to be reused.

**Two forms of asset.**

- **IP package.** A reusable block delivered as a package of three things: its NDF document (intent, contract, freedoms, acceptance criteria), its RTL code, and its constraint files, including τ design constraints (TDC). Tests, reference models and measured results come with it.
- **Skill.** A recorded procedure that tells an agent how to generate a class of block: for example, how to generate a floating-point multiply-accumulate (MAC) unit, or how to generate a clock-domain-crossing FIFO. A skill holds the steps, the parameters, the known pitfalls and the checks the result must pass. An IP package fixes one implementation. A skill produces an implementation to order, which suits blocks whose best form depends on the number format, the clock target or the PDK.

**Gates.** No asset enters the library without its own tests and a CI gate that runs them. The gate covers function (tests against a reference model, and equivalence or formal checks where they exist), specification (`ndf check` and the coverage of contracts by acceptance criteria) and design metrics (PPA on a stated PDK and corner, compared with the figures the asset declares). For a skill, the gate generates blocks at several parameter points and runs the same checks on each. Thresholds sit above the measured noise floor (§4.5). An agent cannot edit the gate it has to pass, and each asset records which gate admitted it and how strong the evidence was.

**Git and CI for the whole design process.** The same discipline applies beyond the library. An agentic chip design project is managed in Git: specification, source, constraints, flow scripts and decision records are all versioned, and every change lands through one step that re-runs the checks (§4.3). CI is the gate ladder run automatically. Because EDA jobs take hours, the gates are tiered: fast checks on every change, synthesis and long regressions nightly, physical implementation per release.

**What exists.** NDF is itself a convention on Markdown and Git, with `ndf check` run as a gate before a change lands. The multi-agent repository practice of §4.3 already uses one worktree per agent and one landing step. pyCircuit's design gallery defines a project layout of this kind (source, NDF documents at layers L0 to L3, independent verification, a pinned dependency record, results), separates a bounded gate tier from nightly runs, and ships agent skills for authoring and review in its repository.

**Open problems.** The compute cost of CI when one job is a multi-hour synthesis or place-and-route run. Commercial EDA licences and proprietary PDKs cannot run on public CI, so private runners must report results in a form the community can trust. Large binary results (layout, tool databases) do not belong in Git and need artifact storage tied to commits by content hash. Verifying a generator or a skill across its parameter space. How an agent finds the right asset. Versioning, quality grades (simulated, mapped, routed, silicon-proven) and the provenance and licence of contributed IP.

**Proposed community deliverables.** An asset package specification (layout, metadata, required evidence); a skill format; a first library of common blocks such as floating-point arithmetic units and synchronous and clock-domain-crossing FIFOs; reference CI pipelines on open tools with tiered gates; a Git workflow guide for agentic design repositories; a catalogue that agents can query.

### 4.12 Further elements raised by the reference documents

The eleven workstreams are a starting list. The reference documents raise more, which the TSC should place:

- **Verification and trust infrastructure.** A ladder of gates in which each rung frees more and proves less (structural identity, logical equivalence per mode, a declared latency window, task-level checks on delivered data), with the rung recorded for each accepted change. Task-level checks let agents re-architect: they reached 0.18–0.63 of the starting cost, against 0.38–0.77 under cycle equivalence. They are checked by simulation today, so machine-checked proofs that an agent writes and an independent kernel verifies are the next step. Open research: equivalence modulo a granted relaxation, scalable incremental and hybrid verification, and whether debug and ECO survive semantic transformation.
- **Other agent-oriented design languages.** Spire, another Python HDL built for agents, keeps optimisation intent in the source (§4.7). The TSC should decide how such languages relate to WS10.
- **Coverage of the whole flow.** RTL-to-GDS is one part. A complete flow also has DFT, low-power intent (UPF), CDC and RDC, timing closure, ECO, analogue and mixed-signal blocks, packaging and test, with defined hand-offs and signoff lists. We propose to use a task-level work breakdown of the front end and back end as the community's coverage matrix, so that progress is visible task by task.
- **Accountability.** In chip projects, execution can be outsourced but signoff responsibility cannot. The same holds for agents: they execute, and a named human signs.
- **Cost and compute.** Token budgets, core-hours and large-memory hosts are a real barrier; shared compute and shared recipes lower it.
- **Silicon validation.** Shuttle runs on open PDKs to show what an agent-optimised, ledger-gated block does in silicon.
- **Compliance.** Licensing, export control and PDK confidentiality (§7.4).

---

## 5. How the Pieces Fit

```mermaid
flowchart TB
  HUM["Humans: architects, reviewers, signoff owners"]
  subgraph SPEC["Intent and constraints"]
    NDF["WS1 NDF spec tree: clauses, decisions, open questions"]
    TAU["WS2 τ description and constraint files"]
    PDK["WS8 PDK, design rules, cell libraries"]
  end
  subgraph HAR["WS3 Open agent harness"]
    P["Propose"] --> G["Gate"] --> M["Measure"] --> S["Select and record"]
  end
  subgraph TOOLS["WS6 and WS7 Tools"]
    T1["Commercial EDA"]
    T2["Open-source EDA"]
    T3["Perception tools"]
    T4["Agent-written programs via run_code"]
  end
  MODEL["WS9 Open-weight foundation model"]
  LANG["WS10 pyCircuit: design source, compiler, simulator, synthesiser"]
  LIB["WS11 Asset library: IP packages and skills, admitted by CI gates"]
  DATA["WS4 Designs, transcripts, decision records, ledgers, measurements"]
  BENCH["WS5 Benchmarks and leaderboard"]

  HUM --> SPEC
  SPEC --> HAR
  MODEL --> HAR
  HAR --> TOOLS
  TOOLS --> HAR
  HAR --> LANG
  LANG --> TOOLS
  LIB --> HAR
  HAR --> LIB
  S --> NDF
  HAR --> DATA
  DATA --> MODEL
  DATA --> BENCH
  BENCH --> MODEL
```

The specification and constraints define what is allowed and what is wanted. The harness drives the model through propose, gate, measure and select, using tools of four kinds. The design itself is written in pyCircuit, whose compiler turns one source into the simulation model and the Verilog that the tools consume. The harness draws reusable parts from the asset library, and results that pass the library's gates are added to it. All of this is kept in Git and checked by CI. Each accepted or rejected step is written back to the specification and stored as data. The data trains the next model and feeds the benchmark, which in turn measures the model and the harness.

---

## 6. Seed Assets

These exist today and can seed the community. Listing an asset here records that it exists; what its owner contributes, and under which licence, is for the owner and the TSC to settle.

| Asset | What it is | Availability |
|---|---|---|
| NDF specification | The definition of NDF: draft v0.1, English and Chinese, with a worked example | Public repository ([github.com/hengliao1972/normative_language](https://github.com/hengliao1972/normative_language)), offered as the starting point for WS1 |
| `ndf` toolchain | check, coverage, trace, status, options, new-id, diff | First implementation in use; release to be agreed |
| τ specification | He Tingbo's ISCAS 2026 keynote and the paper "A time scaling theory for multi-layer electronic systems": the τ scaling law and the definition of LogicFolding | Published, open access (ChinaXiv:202605.00224; *Science China Information Sciences* 69(8), 183401, 2026) |
| Agentic optimiser and τ physical design flow | Two analysis documents: the front-end loop (ASL → NDF → pyCircuit → RTL) and the back-end loop with fine-grained folding | Documents, v0.1 (github.com/hengliao1972/agentic_circuit_optimizer) |
| pyCircuit | Hardware programming language on Python syntax and MLIR, version 6.1: one verified IR to a C++ simulation model and Verilog; a specification check against NDF; an RV32I demonstration core mapped to SKY130 | Open source, BSD-3-Clause ([github.com/PTO-ISA/pyCircuit](https://github.com/PTO-ISA/pyCircuit)), offered as the starting point for WS10 |
| Spire HDL | Python HDL for agents with optimisation intent in the source; compiles to Verilog and AIG netlists with ABC and mockturtle optimisation and a cycle-accurate simulator built in | Open source, BSD-3-Clause-Clear ([github.com/huawei-csl/spire-hdl](https://github.com/huawei-csl/spire-hdl)) |
| RTLScout | Agentic loop for joint code and synthesis optimisation at block level, with selectable model back ends including self-hosted open-weight models; Verilog, Spire and Amaranth flows | Open source, BSD-3-Clause-Clear; paper arXiv:2606.06530 ([github.com/huawei-csl/rtlscout](https://github.com/huawei-csl/rtlscout)) |
| RTLScout-Bench | Leaderboard of models on agentic hardware design tasks: best verified area–delay product, convergence and API cost per run | Public ([plex1.github.io/rtlscout-bench](https://plex1.github.io/rtlscout-bench/)) |
| Beyond Equivalence | Task-level verification that lets agents change the architecture | Paper and repository (github.com/huawei-csl/task-level-optimization) |
| Verilax | NDF-based end-to-end flow: 27 stages from an NDF tree to routed GDS on open tools, with evidence at every stage; reference and benchmark designs: a 6-tap FIR filter and its fork driven to a 100 ps period, an RV32I specification with a golden model, and trees for CVA6 with Ara, XiangShan and MemPool | Repository huawei-csl/verilax, Clear BSD; being prepared for public release |
| Firn PDK | Open predictive 7 nm FinFET PDK, ready for 3D stacking: device models, DRC, double-patterning and LVS decks, standard-cell and SRAM libraries, OpenROAD platform, a two-tier 3D platform and a bond cost model; not for signoff | Repository huawei-csl/firn-pdk, BSD-3-Clause; being prepared for public release |
| firn-orfs-hub | OpenROAD-based 2D and 3D reference flow and cross-PDK benchmark hub: Firn against ASAP7 on one pinned toolchain, with 3D folds of benchmark designs | Repository huawei-csl/firn-orfs-hub, BSD-3-Clause; being prepared for public release together with Firn |
| PULP benchmark suite | 16 designs, 23 variants, synthesis and simulation flows | Open source (github.com/pulp-platform/eda-benchmarks) |
| NormAgent | ETH Zurich project, 2027–28, approved by the EFCL board on 2026-11-20: tests NDF and agentic optimisation on silicon-proven open IP, with open designs and open tools only | Each phase ends with a report and an open-source release |
| Open EDA and PDKs | Yosys, ABC, OpenROAD, OpenSTA, Verilator, KLayout; ASAP7, IHP SG13G2, Sky130, GF180MCU | Open source |

Verilax, the Firn PDK and firn-orfs-hub are still under development. Their owners plan to release the PDK and the reference flow together, to avoid different versions circulating; together with RTLScout, Spire and pyCircuit they would give the community an open, shareable platform from specification to 3D layout.

NormAgent's planned releases line up with the workstreams: a benchmark for brownfield testing (month 6), an assessment of brownfield and greenfield approaches on arithmetic circuits and datapaths (month 12), first white-box EDA results (month 12), a scaled-up verification methodology (month 18), AI-generated hardware IP with PPA and compute cost (month 24), and EDA tools integrated with the agent (month 24).

---

## 7. Organisation and Governance

### 7.1 Start from a Technical Steering Committee

We propose to start with a TSC and let it shape everything else. The proposed founding composition is below. It is an invitation: each institution's participation is subject to its own confirmation.

| Organisation | Proposed role |
|---|---|
| HiSilicon | Coordinator; founding TSC member |
| DeepSeek | Founding TSC member |
| Kimi (Moonshot AI) | Founding TSC member; foundation model provider |
| GLM (Zhipu AI) | Founding TSC member; foundation model provider |
| ModelBest (面壁智能) | Founding TSC member; foundation model provider |
| ETH Zurich (Switzerland) | Founding TSC member |
| Tsinghua University | Founding TSC member |
| Fudan University | Founding TSC member |
| The Hong Kong University of Science and Technology (HKUST) | Founding TSC member |

Further members join by the process the TSC defines.

### 7.2 What the TSC does

- Ratifies the charter, the name and the operating rules.
- Sets the technical direction and the roadmap, and creates or closes working groups.
- Approves specifications and releases (NDF, constraint files, tool interfaces, benchmark rules, data formats).
- Decides the licence and IP policy and the rules for data contribution.
- Admits new members and appoints working-group leads.
- Rules on benchmark integrity: hidden tests, holdouts, result validation.

The coordinator convenes the TSC, keeps the records and runs the secretariat in the founding phase.

### 7.3 Working groups

We propose one working group per workstream (WS1–WS11), each with a lead, a public repository and a public backlog, plus cross-cutting groups for verification and trust, and for compliance. Working groups can be merged or split by the TSC.

### 7.4 Operating rules

The community will adopt operating rules similar to those of established open-source communities to provide its governance. The founding TSC will confirm the reference model and adapt it. As a draft for discussion:

- **Open participation.** Anyone may contribute; standing comes from contribution.
- **Transparency.** Public repositories, public meeting notes, public decision records.
- **Decisions.** Consensus first; a vote of the TSC when consensus is not reached.
- **Neutrality.** No specification, benchmark or interface may favour one vendor's model, tool or PDK.
- **Licence (proposal).** Apache-2.0 is proposed for what the community itself produces: software, simulation models, hardware descriptions, specifications and documentation. Model weights are open. The TSC decides the licence in session; until then this is a proposal. Seed assets and third-party sources keep their own licences, which are also permissive: Apache-2.0 and Solderpad for the PULP suite and NormAgent, BSD-3-Clause for pyCircuit.
- **Contributions.** A contributor agreement or sign-off, with provenance for code, designs, data and transcripts.
- **Compliance.** Applicable export-control rules are observed. Proprietary PDKs, commercial tool internals and confidential designs do not enter open repositories, open datasets or open model weights.
- **Records.** Decisions are kept as decision records with rationale and rejected alternatives, and open issues as tracked questions, in the same style the community asks of its designs.

---

## 8. Proposed Roadmap

This is a proposal for the TSC to revise. Dates count from the founding of the TSC.

| Phase | Time | Aim | Indicative outputs |
|---|---|---|---|
| 0 Founding | Months 0–3 | Form the TSC, agree the charter, choose the name | Charter, operating rules, working groups, public repositories |
| 1 Common ground | Months 3–9 | Fix the shared formats and a first benchmark | NDF specification and toolchain v1; constraint-file specification v0.1; tool-interface specification v0.1; benchmark v0 on the PULP suite; reference harness, first release; pyCircuit language specification and conformance tests v1; asset package specification and reference CI pipeline v0.1 |
| 2 Scale | Months 9–18 | Grow designs, tools and data | Dataset v1 with NDF trees; leaderboard with cost and evidence strength; perception-tool library; trajectory format and first public corpus; one small core DRC- and LVS-clean on an open PDK; benchmark designs available in pyCircuit source; a first asset library of common blocks, as IP packages and skills |
| 3 Flywheel | Months 18–36 | Train on community data and close the loop | First open-weight model trained on community trajectories; agent-written tools calibrated against references; a synthesis path from the pyCircuit IR; SoC-scale benchmark track; a shuttle run for silicon validation |

---

## 9. Call for Interest

### 9.1 Who should respond

- Universities and research institutes working on architecture, circuits, EDA, formal methods or machine learning.
- Developers of open-weight AI models and agent frameworks.
- Chip design teams, as users, design contributors and benchmark participants.
- EDA developers, commercial and open source.
- Open-hardware projects and foundations, and providers of open PDKs or shuttle access.
- Providers of compute.

### 9.2 What to tell us

1. **Organisation and contact person.**
2. **Level of interest:** TSC member, working-group lead, contributor, user, or observer.
3. **Workstreams of interest** (WS1–WS11, or the additional elements of §4.12).
4. **What you could contribute:** people, designs, tools, data, models, compute, shuttle access, funding.
5. **What you need from the community** to take part.
6. **Comments** on scope, governance, licences, the roadmap, and what is missing from this list.
7. **Your proposal for the name** (§9.3).

Please send responses to the coordinator: ⟨TBD: contact name and address⟩, by ⟨TBD: date⟩.

### 9.3 Call for proposals: the name of the community

The community does not have a name yet. This document uses "the community" throughout. We call for proposals. A good name:

- is short and easy to say in both English and Chinese;
- is neutral, carrying no company or product name;
- says something about open, AI and chips;
- is free of obvious trademark conflicts and available as a repository organisation and web domain.

Please send the name in English and Chinese, its expansion if it is an acronym, and one or two sentences of rationale. The founding TSC will choose.

---

## 10. Open Questions

Kept in the open, in the spirit of the formats we propose.

| ID | Question |
|---|---|
| Q-001 | What is the name of the community? (§9.3) |
| Q-002 | Which existing open-source community's operating rules serve as the reference model? (§7.4) |
| Q-003 | What is the legal home: an existing foundation, a new one, or a memorandum among members to start with? |
| Q-004 | Which licence does the community adopt? Apache-2.0 is proposed (§7.4) and the TSC decides in session. Does the same licence cover hardware, datasets, trajectories and model weights, or do these need their own terms? |
| Q-005 | How are contributed transcripts governed: consent, anonymisation, and removal on request? |
| Q-006 | Which in-house assets do their owners contribute, and on what schedule? (§6) |
| Q-007 | How is benchmark integrity protected once models are trained on community data? |
| Q-008 | How do commercial EDA and proprietary PDKs take part without breaching licence or confidentiality terms? |
| Q-009 | How is shared compute funded and allocated? |
| Q-010 | What is the first target for silicon validation, and on which PDK? |

---

## Appendix A — Source Documents Consolidated

| Source | Content used |
|---|---|
| [hengliao1972/normative_language](https://github.com/hengliao1972/normative_language): `normative_language.md` and `normative_language_cn.md` | The definition of NDF, proposal v0.1: problem, middle path, clause format, layers, decision records, ingestion, toolchain, limitations, execution plan |
| `EFCL_Proposal_Benini_NormAgent-v2.pdf` | NormAgent project proposal: context, state of the art, three work packages, milestones, licences |
| `2026-11-20-NormAgent-efcl-luca.pptx` | Prof. Benini's EFCL talk: specialisation, agentic optimisation, the challenges of agentic flows, goal and approach of NormAgent |
| `2026-08-24-benini-efcl-ndf-verilax.pdf` | NDF and Verilax introduction: feedback-loop crisis, two scarcities, clauses as permissions, gate ladder, the loop, research questions |
| `2026-12-01-agentic_topic_long_version.pptx` | Agentic hardware design overview: state of the art and gaps, RTLScout and Spire, Beyond Equivalence, Verilax, sample designs, limits of open tools, plan |
| `what_is_cot.md` and `what_is_cot.pdf` | Chip project flow from architecture to delivery, task-level front-end and back-end EDA flow, data formats, toolchain map, signoff lists, responsibility model |
| [pulp-platform/eda-benchmarks](https://github.com/pulp-platform/eda-benchmarks) | PULP benchmark suite v0.2.2: designs, flows, technologies, limitations |
| huawei-csl/verilax, huawei-csl/firn-pdk, huawei-csl/firn-orfs-hub (pre-release) | NDF-based end-to-end flow and reference designs; open 3D-ready 7 nm PDK and bond cost model; OpenROAD-based 2D and 3D reference flow |
| [huawei-csl/rtlscout](https://github.com/huawei-csl/rtlscout), [huawei-csl/spire-hdl](https://github.com/huawei-csl/spire-hdl), [RTLScout-Bench](https://plex1.github.io/rtlscout-bench/) | Agentic RTL optimisation loop; agent-oriented Python HDL; model leaderboard for agentic hardware design |
| [PTO-ISA/pyCircuit](https://github.com/PTO-ISA/pyCircuit) | pyCircuit 6.1, source for WS10: language and compiler overview, simulation, agent authoring guide, known limitations, benchmark ports, RV32I demonstration core |
| `agentic_circuit_optimizer/agentic_tao_physical_design_flow.md` and `agentic_circuit_optimizer.md` | Supplementary source for WS2 and WS3, cited by the overview above: τ fine-grained folding, tier annotation, agent-ready tool contract, front-end and back-end loops |

Not carried over from the sources: unpublished results under review, project budgets, and internal schedules.

## Appendix B — The PULP Benchmark Suite at a Glance

Repository: [github.com/pulp-platform/eda-benchmarks](https://github.com/pulp-platform/eda-benchmarks), version 0.2.2. Cell counts are the repository's approximate estimates; clock periods are approximate ASAP7 synthesis targets from the included SDC files, not achieved frequencies.

| Design | Variant | Cells | Clock period | Description |
|---|---|---:|---:|---|
| Ara | `default` | 1M | 1.0 ns | RISC-V vector accelerator |
| Cheshire | `default` | 500k | 1.0 ns | Linux-capable RISC-V SoC built around CVA6 |
| CV32E40P | `default` | 20k | 1.0 ns | Compact 32-bit embedded RISC-V core |
| CVA6 | `default` | 200k | 1.0 ns | 64-bit application-class RISC-V core |
| CVFPU | `fp32_fma` | 10k | (I/O) 1.5 ns | FP32 fused multiply-add datapath, combinational |
| CVFPU | `full` | 200k | 2.0 ns | Multi-format floating-point unit |
| Ibex | `minimal` | 20k | 1.0 ns | Compact 32-bit RISC-V core configuration |
| Ibex | `full` | 500k | 1.0 ns | Feature-rich 32-bit RISC-V core configuration |
| ITA | `default` | 500k | 1.0 ns | Integer transformer-attention accelerator |
| MemPool | `minpool` | 1M | 3.0 ns | Shared-L1 many-core system, 16 RISC-V cores |
| MemPool | `mempool` | 10M | TBD | Shared-L1 many-core system, 256 RISC-V cores |
| MemPool | `terapool` | 50M | TBD | Shared-L1 many-core system, 1024 RISC-V cores |
| NVDLA | `top` | 1M | 1.0 ns | NVIDIA deep-learning accelerator (`nv_small_256_full`) |
| O-POPE | `default` | 500k | 1.0 ns | Pipelined outer-product GEMM accelerator |
| PULP C910 | `default` | 1M | 1.0 ns | AXI-wrapped 64-bit T-Head C910 RISC-V core |
| RedMulE | `default` | 5M | 1.5 ns | Reduced-precision matrix-multiplication accelerator |
| Serial Link | `default` | 10k | 0.5 ns | PULP chip-to-chip serial-link controller |
| Snitch Cluster | `minimal` | 1M | 1.0 ns | Minimal cluster, one compute and one DMA core |
| Snitch Cluster | `default` | 2M | 2.0 ns | Default cluster, eight compute cores and one DMA core |
| Snitch Cluster | `default_latch` | 2M | 2.0 ns | Default cluster with latch-based register files |
| Snitch Cluster | `occamy` | 100M | TBD | Occamy-scale aggregate of 48 default clusters |
| Spatz | `default` | 2M | 2.0 ns | Compact RISC-V vector coprocessor cluster |
| SPI Host | `default` | 20k | 0.5 ns | PULP-maintained OpenTitan SPI host controller |

- **Packages:** an RTL-only archive for elaboration and synthesis, and a simulation archive that adds testbenches, firmware and data.
- **Flows:** elaboration and synthesis with Yosys and its Slang SystemVerilog front end; simulation with Verilator, running upstream test programs, compliance suites and regressions per design. The largest variants are synthesised hierarchically.
- **Technologies:** ASAP7 (with SDC files), GF180MCU 7-track and 9-track, and IHP SG13G2 (C4M library).
- **Licences:** repository scripts under Apache-2.0, support files under Solderpad 0.51; each upstream design keeps its own licence.
- **Stated limitations:** no physical-design flow; no SRAM macros (behavioural models in simulation, black boxes in synthesis); no check of functional correctness or equivalence after synthesis; the synthesis flow does not read the SDC files and does not establish timing closure; simulation does not validate X propagation.

## Appendix C — References

Works cited above, as given in the source documents.

- ArchEval: C. Wang et al., "ArchEval: Measuring AI Agents as Computer Architects", arXiv:2607.03601, 2026.
- GenAI for Systems: A. Tschand et al., "GenAI for Systems: Recurring Challenges and Design Principles from Software to Silicon", arXiv:2602.15241, 2026.
- Design Conductor: The Verkor Team, "Design Conductor: An agent autonomously builds a 1.5 GHz Linux-capable RISC-V CPU", arXiv:2603.08716, 2026.
- HORIZON: C. Yu et al., "Agentic Hardware Design as Repository-Level Code Evolution", arXiv:2606.28279, 2026.
- CHIA: A. Cui et al., "CHIA: An open-source framework for principled, agentic AI-driven hardware/software co-design research", arXiv:2606.27350, 2026.
- QuArch: S. Prakash et al., "QuArch: A Benchmark for Evaluating LLM Reasoning in Computer Architecture", arXiv:2510.22087, 2026.
- RTLScout: F. Arnold et al., "RTLScout: Joint Agentic Code and Synthesis Optimization for Efficient Digital Circuits", arXiv:2606.06530, 2026.
- Beyond Equivalence: F. Arnold et al., "Beyond Equivalence: Task-Level Verification Unlocks Architectural Optimizations by LLM Agents", NeurIPS 2026 Workshop on AI for Chip Design.
- CPPL: S. Yin et al., "CPPL: A Circuit Prompt Programming Language", arXiv:2605.17892, 2026.
- Dr. RTL: W. Fang et al., "Dr. RTL: Autonomous Agentic RTL Optimization through Tool-Grounded Self-Improvement", arXiv:2604.14989, 2026.
- ChipSeek: Z. Chen et al., "ChipSeek: Optimizing Verilog Generation via EDA-Integrated Reinforcement Learning", arXiv:2507.04736.
- Alpha-RTL: P. Zhou et al., "Alpha-RTL: Test-Time Training for RTL Hardware Optimization", arXiv:2606.05253, 2026.
- RTLRewriter: X. Yao et al., "RTLRewriter: Methodologies for Large Models aided RTL Code Optimization", ICCAD 2024.
- VerilogEval: N. Pinckney et al., "Revisiting VerilogEval: A Year of Improvements in Large-Language Models for Hardware Code Generation", arXiv:2408.11053.
- MemPool: S. Riedel et al., "MemPool: A Scalable Manycore Architecture with a Low-Latency Shared L1 Memory", IEEE TC 72(12), 2023.
- Architecture 2.0: V. Janapa Reddi, "Architecture 2.0: Principles of AI-Native System and Chip Design", online book, 2026.
- τ scaling and LogicFolding: T. He, "A time scaling theory for multi-layer electronic systems", Science China Information Sciences 69(8), 183401, 2026, doi:10.1007/s11432-026-5028-5; preprint ChinaXiv:202605.00224, 2026-05-25.
- τ keynote: T. He, "Exploration and Practice of New Paths for Semiconductors", keynote, IEEE International Symposium on Circuits and Systems (ISCAS 2026), Shanghai, 2026-05-25.
- RFC 2119 keyword conventions; ARM Architecture Specification Language; EARS; Doorstop; Architecture Decision Records (prior art for NDF).

## Appendix D — Glossary

| Term | Meaning |
|---|---|
| Agentic harness | The software around a model that gives it tools, runs the loop, enforces gates and records results |
| Asset library | The community's collection of reusable design assets, as IP packages or skills, each admitted by a CI gate |
| Brownfield / greenfield | Optimising existing RTL / generating a design from its specification |
| CI | Continuous integration: checks that run automatically on every change before it lands |
| Clause | The atomic normative statement in NDF, with a stable ID |
| Decision record | A short record of a decision, its context and the alternatives rejected |
| Firn | Open predictive 7 nm FinFET PDK derived from ASAP7, with a two-tier 3D platform; self-consistent, not for signoff |
| Gate | A fixed check that a candidate must pass before it is measured or accepted |
| IP package | A reusable block delivered as NDF document, RTL code and constraint files, with its tests and measured results |
| LogicFolding | The published name of the τ technique: a design methodology that partitions circuits across vertically stacked active tiers |
| MLIR | Multi-Level Intermediate Representation, the LLVM compiler infrastructure on which the pyCircuit compiler is built |
| NDF | Normative Description Format, defined in [github.com/hengliao1972/normative_language](https://github.com/hengliao1972/normative_language) |
| Obligation ledger | One row per exploited freedom: the grant, the check that discharged it, and the strength of the check |
| Oracle | An independent reference that decides whether a result is correct |
| PDK | Process design kit |
| PPA | Power, performance, area |
| pyCircuit | Hardware programming language on Python syntax, with an MLIR-based compiler that emits a C++ simulation model and Verilog from one verified IR ([github.com/PTO-ISA/pyCircuit](https://github.com/PTO-ISA/pyCircuit)) |
| RSI | Recursive self-improvement |
| Skill | A recorded procedure that tells an agent how to generate a class of block, with the checks the result must pass |
| τ | HiSilicon's logic-folding technique (LogicFolding): it partitions one design into a multi-layer design by folding logic at fine grain onto stacked active tiers. Specified in He Tingbo's ISCAS 2026 keynote and paper (Appendix C) |
| τ design constraints (TDC) | The description and constraint files that tell the τ flow how to fold: tier assignment, cross-tier timing, stacking resources and physical limits |
| τ flow | Physical design flow from RTL to a multi-layer stacked layout using τ folding; adds path-aware netlist partitioning to the standard flow |
| τ scaling law | 韬（τ）定律: progress measured by reducing a characteristic time constant τ at every layer from transistor to system, where Moore's law measured it by shrinking geometry. The τ technique is named after it |
| Tier | One die in a stack (as distinct from a metal layer) |
| TSC | Technical Steering Committee |
| Verilax | Verified relaxation: agents use the freedoms the specification grants, under gates they cannot weaken |
