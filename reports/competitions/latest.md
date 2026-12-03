# Competition Tracer — 2026-12-03

Letzter Check: 2026-12-03T09:13:49+00:00 · Heute erfasst: 5 · Aus früheren Tagen zur Zustellung übernommen: 0 · Fehler: 1

Tägliche Momentaufnahme; keine vollständige Blockhistorie und keine Ausführung eingereichten Codes.

**Unvollständiger Check: Fehler sind keine Entwarnung.**

## The Innovation Game

Live algorithm submissions, public source branches and protocol status. Daily snapshots are not a replay of every blockchain block.

- **[tig-live](<https://github.com/tig-foundation/tig-monorepo>)** (deep): unvollständig.
  {"baseline": false, "baseline_content_uninspected": 290, "block_height": 1453617, "block_id": "6be341fd64b806300f076e9ead6f0c47", "coverage": "daily block snapshot; not an exhaustive block history", "depth": "deep", "pending_sources": 231, "public_branches": 755, "records": 826, "round": 145, "source_checks": 30, "source_coverage": "partial: pending branches are retained for later runs", "source_errors": 0}
  Fehler: TIG source coverage incomplete: 231 branches pending after 30 checks (max_source_checks=30); no pending source snapshot was advanced
- **[tig-papers](<https://arxiv.org>)** (deep): ok.
  {"baseline": false, "cutoff": "2026-11-28T20:25:09.746695Z", "pages": 1, "papers_observed": 0, "seed_papers": 0}

### TIG hgs_talos: active

Typ: submission · Quelle: tig-live
Erfasst: 2026-12-03T09:13:49+00:00

[Originalquelle](<https://github.com/tig-foundation/tig-monorepo/tree/vehicle_routing/hgs_talos/tig-algorithms/>)

Adoption: 2.07% → 7.37%

```json
{
  "record_kind": "code",
  "algorithm_id": "c002_a127",
  "stage": "active",
  "state": {
    "block_confirmed": 1418172,
    "round_submitted": 141,
    "round_pushed": 143,
    "round_active": 145,
    "round_merged": null,
    "banned": false
  },
  "details": {
    "name": "hgs_talos",
    "player_id": "0xfe2a215c01a1d98f9364619a68798cce8442ef9c",
    "challenge_id": "c002",
    "algorithm_id": "c002_a110",
    "fee_paid": "10000000000000000000"
  },
  "adoption": 0.07368066302470205,
  "compile_success": true,
  "block_id": "6be341fd64b806300f076e9ead6f0c47",
  "height": 1453617,
  "public": true
}
```

### TIG source updated: satisfiability/sat_talos_v2

Typ: source · Quelle: tig-live
Erfasst: 2026-12-03T09:13:49+00:00

[Originalquelle](<https://github.com/tig-foundation/tig-monorepo/tree/c67d6c44af01d48d7bb4b0521746da1e4c13997e/tig-algorithms>)

```text
8 added/changed source files; 0 removed; 8 source files total.
README metadata (author supplied):
* **Challenge Name:** satisfiability
* **Algorithm Name:** sat_talos_v2
* **Identity of Submitter:** zhenglcc
* **Identity of Creator of Algorithmic Method:** zhenglcc
* **Unique Algorithm Identifier (UAI):** null
Text analysis limited to 4/8 changed files; all source hashes recorded
Stored excerpt truncated: tig-algorithms/src/satisfiability/sat_talos_v2/README.md
Text omitted for oversized/unknown-size file: tig-algorithms/src/satisfiability/sat_talos_v2/track1.rs
```

```json
{
  "branch": "satisfiability/sat_talos_v2",
  "head": "c67d6c44af01d48d7bb4b0521746da1e4c13997e",
  "previous_head": "c67d6c44af01d48d7bb4b0521746da1e4c13997e",
  "changed_files": [
    "tig-algorithms/src/satisfiability/sat_talos_v2/README.md",
    "tig-algorithms/src/satisfiability/sat_talos_v2/fuel.rs",
    "tig-algorithms/src/satisfiability/sat_talos_v2/mod.rs",
    "tig-algorithms/src/satisfiability/sat_talos_v2/track1.rs",
    "tig-algorithms/src/satisfiability/sat_talos_v2/track2.rs",
    "tig-algorithms/src/satisfiability/sat_talos_v2/track3.rs",
    "tig-algorithms/src/satisfiability/sat_talos_v2/track4.rs",
    "tig-algorithms/src/satisfiability/sat_talos_v2/track5.rs"
  ],
  "removed_files": [],
  "source_fingerprint": "da23c89e90eba36d7866"
}
```

## Sakana AI — Core War / Digital Red Queen

Competitive assembly-program research framework. No continuously operated public submission leaderboard has been verified.

- **[drq-code](<https://github.com/SakanaAI/drq>)** (standard): ok.
  {"baseline": false, "changes": 0, "commit": "6b2f4459f9dc53f3e533ed5f1263129df71067d7", "depth": "standard", "diffs_attempted": 0, "diffs_omitted_by_limit": 0, "files": 653}
- **[drq-project](<https://pub.sakana.ai/drq/>)** (standard): ok.
  {"baseline": false, "characters": 44337, "embedded_json_blocks": 0, "javascript_evaluated": false, "linked_resources": 18}
- **[core-war-papers](<https://arxiv.org>)** (standard): ok.
  {"baseline": false, "cutoff": "2026-11-28T20:25:12.927081Z", "pages": 1, "papers_observed": 1, "seed_papers": 1}

Keine neuen Ereignisse erfasst. Quellenstatus oben beachten.

## Sakana AI — Sudoku-Bench research and status

The official repository currently marks Sudoku-Bench discontinued; watch for status changes, benchmark updates and new research.

- **[sudoku-repository](<https://github.com/SakanaAI/Sudoku-Bench>)** (deep): ok.
  {"baseline": false, "changes": 0, "commit": "48fd26702ecedbecfe1ffdd3edc91a346c1137e8", "depth": "deep", "diffs_attempted": 0, "diffs_omitted_by_limit": 0, "files": 1}
- **[sudoku-project](<https://pub.sakana.ai/sudoku/>)** (light): ok.
  {"baseline": false, "characters": 8635, "embedded_json_blocks": 0, "javascript_evaluated": false, "linked_resources": 26}
- **[sudoku-papers](<https://arxiv.org>)** (light): ok.
  {"baseline": false, "cutoff": "2026-11-28T20:25:18.440597Z", "pages": 1, "papers_observed": 3, "seed_papers": 1}

### Teaching Transformers to Solve Combinatorial Problems through Efficient Trial & Error

Typ: paper_discovered · Quelle: sudoku-papers
Erfasst: 2026-12-03T09:13:49+00:00
Veröffentlicht: 2025-09-26T07:57:34Z
Aktualisiert: 2026-11-29T10:23:26Z

[Originalquelle](<https://arxiv.org/abs/2509.22023v3>)

Despite their proficiency in various language tasks, Large Language Models (LLMs) struggle with combinatorial problems like Satisfiability, Traveling Salesman Problem, or even basic arithmetic. We address this gap through a novel trial & error approach for solving problems in the class NP, where candidate solutions are iteratively generated and efficiently validated using verifiers. We focus on the paradigmatic task of Sudoku and achieve state-of-the-art accuracy (99%) compared to prior neuro-symbolic approaches. Unlike prior work that used custom architectures, our method employs a vanilla decoder-only Transformer (GPT-2) without external tools or function calling. Our method integrates imitation learning of simple Sudoku rules with an explicit Depth-First Search (DFS) exploration strategy involving informed guessing and backtracking. Moving beyond imitation learning, we seek to minimize the number of guesses until reaching a solution. This is achieved using depth-1 guessing, showing empirically that almost all Sudoku can be solved using the puzzle's rules with at most one guess. We provide a rigorous analysis of this setup formalizing its connection to a contextual variant of Min-Sum Set Cover, a well-studied problem in algorithms and stochastic optimization.

```json
{
  "paper_id": "2509.22023",
  "version": 3,
  "updated": "2026-11-29T10:23:26Z",
  "authors": [
    "Panagiotis Giannoulis",
    "Yorgos Pantis",
    "Christos Tzamos"
  ],
  "previous_version": null
}
```

### Order-Marginalized Scoring for Any-Order Autoregressive Models

Typ: paper_published · Quelle: sudoku-papers
Erfasst: 2026-12-03T09:13:49+00:00
Veröffentlicht: 2026-12-01T22:22:14Z
Aktualisiert: 2026-12-01T22:22:14Z

[Originalquelle](<https://arxiv.org/abs/2612.02848v1>)

Any-order autoregressive models are trained under an objective that is symmetric over decoding orders, but at sampling time a single order must be committed to. A common task with such models is to evaluate the log-probability of a candidate sequence. We show that this evaluation depends substantially on the decoding order used to compute it: for a model trained on a synthetic grammar, different orders yield different most-likely completions; for a model pre-trained on OpenWebText, different orders rank the same candidates differently on most inputs. We characterize this phenomenon and propose Order-Marginalized Scoring (OMS), a simple Monte Carlo estimator of the per-order log-probability averaged over decoding orders. We use it in two algorithms: a reranker over a fixed candidate pool, and a stochastic best-of-N decoder. OMS helps on two structurally order-agnostic tasks: on Sudoku puzzles with 28 given digits, we show that OMS improves exact-match accuracy from 67% with single-order scoring to 85%; on a zero-shot protein-stability benchmark, OMS improves the Spearman correlation between log-probability scores and experimental folding stabilities for 335 out of 337 wild-type proteins. On text infilling, however, OMS does not improve accuracy over reranking with a single random order. These results suggest that OMS is a useful alternative to per-order scoring for order-agnostic tasks where log-likelihood tracks the quantity of interest.

```json
{
  "paper_id": "2612.02848",
  "version": 1,
  "updated": "2026-12-01T22:22:14Z",
  "authors": [
    "Arthur Deng",
    "Sebastian Thrun"
  ],
  "previous_version": null
}
```

## Assembly, program evolution and artificial life

Related research, including Google's Paradigms of Intelligence team; these publications are not Sakana competition entries.

- **[google-poi-publications](<https://github.com/paradigms-of-intelligence/.github>)** (deep): ok.
  {"baseline": false, "changes": 0, "commit": "836952fa24feaf492c3c4e7d9c063267a0a1b75a", "depth": "deep", "diffs_attempted": 0, "diffs_omitted_by_limit": 0, "files": 1}
- **[google-computational-life-code](<https://github.com/paradigms-of-intelligence/cubff>)** (light): ok.
  {"baseline": false, "changes": 0, "commit": "f212e849027c98fcf4b242eccfb5fed435223e23", "depth": "light", "diffs_attempted": 0, "diffs_omitted_by_limit": 0, "files": 60}
- **[assembly-alife-papers](<https://arxiv.org>)** (light): ok.
  {"baseline": false, "cutoff": "2026-11-28T20:25:27.587712Z", "pages": 1, "papers_observed": 4, "seed_papers": 4}

### Tapes Together Strong: The Co-evolution of Computation and Cooperation

Typ: paper_updated · Quelle: assembly-alife-papers
Erfasst: 2026-12-03T09:13:49+00:00
Veröffentlicht: 2026-09-09T20:38:56Z
Aktualisiert: 2026-12-02T18:54:45Z

[Originalquelle](<https://arxiv.org/abs/2609.10817v2>)

How does cooperation evolve in complex agentic systems? Prior work in evolutionary game theory studies why individuals are incentivized to cooperate by isolating social interactions from the physical costs of behavior, while artificial life models traditionally study emergent self-replication without formalizing the dilemma between acquiring resources and preserving the shared energy needed to reproduce. In contrast, we introduce Autopoietic Game Theory, a computational model where social interactions, replication mechanisms, and their associated computational costs are endogenous and simultaneously co-evolving. We study these dynamics using a computational substrate of randomly initialized programs in Z80 machine code, showing empirically, and motivating with a simplified theoretical model, that embedding a social dilemma directly into the physics of computation can favor the emergence of self-replicating, cooperative strategies. When resources are scarce, our analysis shows that defection can become self-limiting even in well-mixed populations: parasitic stealing destroys shared energy, slows execution, and can prevent reliable replication. Empirically, evolved programs suppress stealing across several Z80 environments, while spatial assortment further supports structural complexity and task performance. We further show that the framework can incorporate exogenous pressures, such as math tasks structured as sequential social dilemmas, when rewards are tied to computation budgets. These results suggest that coupling an agent's capacity for computation to its available energy transforms cooperation into a dominant scaffolding for building sustainable, self-organizing systems.

```json
{
  "paper_id": "2609.10817",
  "version": 2,
  "updated": "2026-12-02T18:54:45Z",
  "authors": [
    "Kunal Jha",
    "Francesco Cicala",
    "Blaise Agüera y Arcas",
    "Blake Aaron Richards",
    "Natasha Jaques",
    "Max Kleiman-Weiner",
    "Eyvind Niklasson"
  ],
  "previous_version": 1
}
```

