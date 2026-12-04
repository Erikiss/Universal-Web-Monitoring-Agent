# Competition Tracer — 2026-12-04

Letzter Check: 2026-12-04T16:07:42+00:00 · Heute erfasst: 6 · Aus früheren Tagen zur Zustellung übernommen: 0 · Fehler: 1

Tägliche Momentaufnahme; keine vollständige Blockhistorie und keine Ausführung eingereichten Codes.

**Unvollständiger Check: Fehler sind keine Entwarnung.**

## The Innovation Game

Live algorithm submissions, public source branches and protocol status. Daily snapshots are not a replay of every blockchain block.

- **[tig-live](<https://github.com/tig-foundation/tig-monorepo>)** (deep): unvollständig.
  {"baseline": false, "baseline_content_uninspected": 263, "block_height": 1455475, "block_id": "d4c0f144acb8b47f4b53b6c0f93e489a", "coverage": "daily block snapshot; not an exhaustive block history", "depth": "deep", "pending_sources": 201, "public_branches": 755, "records": 827, "round": 145, "source_checks": 30, "source_coverage": "partial: pending branches are retained for later runs", "source_errors": 0}
  Fehler: TIG source coverage incomplete: 201 branches pending after 30 checks (max_source_checks=30); no pending source snapshot was advanced
- **[tig-papers](<https://arxiv.org>)** (deep): ok.
  {"baseline": false, "cutoff": "2026-12-01T09:14:57.029874Z", "pages": 1, "papers_observed": 0, "seed_papers": 0}

### TIG rceprobe01: submitted

Typ: submission · Quelle: tig-live
Erfasst: 2026-12-04T16:07:42+00:00

[Originalquelle](<https://docs.tig.foundation/innovators/code-submission>)

Newly observed submission

```json
{
  "record_kind": "code",
  "algorithm_id": "c001_a151",
  "stage": "submitted",
  "state": {
    "block_confirmed": 1453735,
    "round_submitted": 145,
    "round_pushed": 147,
    "round_active": null,
    "round_merged": null,
    "banned": false
  },
  "details": {
    "name": "rceprobe01",
    "player_id": "0xed965fa467e5aef3be138e21b86217eee8334360",
    "challenge_id": "c001",
    "algorithm_id": null,
    "fee_paid": "10000000000000000000"
  },
  "adoption": null,
  "compile_success": null,
  "block_id": "d4c0f144acb8b47f4b53b6c0f93e489a",
  "height": 1455475,
  "public": false
}
```

### TIG source updated: satisfiability/talos

Typ: source · Quelle: tig-live
Erfasst: 2026-12-04T16:07:42+00:00

[Originalquelle](<https://github.com/tig-foundation/tig-monorepo/tree/67ac5aaa17f278611f6d32ae1c53968bf0dbb496/tig-algorithms>)

```text
8 added/changed source files; 0 removed; 8 source files total.
README metadata (author supplied):
* **Challenge Name:** satisfiability
* **Algorithm Name:** talos
* **Identity of Submitter:** zhenglcc
* **Identity of Creator of Algorithmic Method:** zhenglcc
* **Unique Algorithm Identifier (UAI):** null
Text analysis limited to 4/8 changed files; all source hashes recorded
Stored excerpt truncated: tig-algorithms/src/satisfiability/talos/README.md
Text omitted for oversized/unknown-size file: tig-algorithms/src/satisfiability/talos/track1.rs
```

```json
{
  "branch": "satisfiability/talos",
  "head": "67ac5aaa17f278611f6d32ae1c53968bf0dbb496",
  "previous_head": "67ac5aaa17f278611f6d32ae1c53968bf0dbb496",
  "changed_files": [
    "tig-algorithms/src/satisfiability/talos/README.md",
    "tig-algorithms/src/satisfiability/talos/fuel.rs",
    "tig-algorithms/src/satisfiability/talos/mod.rs",
    "tig-algorithms/src/satisfiability/talos/track1.rs",
    "tig-algorithms/src/satisfiability/talos/track2.rs",
    "tig-algorithms/src/satisfiability/talos/track3.rs",
    "tig-algorithms/src/satisfiability/talos/track4.rs",
    "tig-algorithms/src/satisfiability/talos/track5.rs"
  ],
  "removed_files": [],
  "source_fingerprint": "cf67077f9c5f35b75c5c"
}
```

### TIG source updated: satisfiability/tekinon_v3

Typ: source · Quelle: tig-live
Erfasst: 2026-12-04T16:07:42+00:00

[Originalquelle](<https://github.com/tig-foundation/tig-monorepo/tree/72e523a1e87afed75b34ec3dba0bf99f888459e6/tig-algorithms>)

```text
3 added/changed source files; 0 removed; 3 source files total.
README metadata (author supplied):
* **Challenge Name:** satisfiability
* **Algorithm Name:** tekinon_v3
* **Identity of Submitter:** tilk
* **Identity of Creator of Algorithmic Method:** null
* **Unique Algorithm Identifier (UAI):** null
Stored excerpt truncated: tig-algorithms/src/satisfiability/tekinon_v3/mod.rs
Stored excerpt truncated: tig-algorithms/src/satisfiability/tekinon_v3/screen.rs
```

```json
{
  "branch": "satisfiability/tekinon_v3",
  "head": "72e523a1e87afed75b34ec3dba0bf99f888459e6",
  "previous_head": "72e523a1e87afed75b34ec3dba0bf99f888459e6",
  "changed_files": [
    "tig-algorithms/src/satisfiability/tekinon_v3/README.md",
    "tig-algorithms/src/satisfiability/tekinon_v3/mod.rs",
    "tig-algorithms/src/satisfiability/tekinon_v3/screen.rs"
  ],
  "removed_files": [],
  "source_fingerprint": "f045e03a72d809ef38a3"
}
```

### TIG source updated: satisfiability/ubelos

Typ: source · Quelle: tig-live
Erfasst: 2026-12-04T16:07:42+00:00

[Originalquelle](<https://github.com/tig-foundation/tig-monorepo/tree/7d5689179c03505d9d5a7db171576f81b50738d4/tig-algorithms>)

```text
4 added/changed source files; 0 removed; 4 source files total.
README metadata (author supplied):
* **Challenge Name:** satisfiability
* **Algorithm Name:** ubelos
* **Identity of Submitter:** ubelai
* **Identity of Creator of Algorithmic Method:** null
* **Unique Algorithm Identifier (UAI):** null
Stored excerpt truncated: tig-algorithms/src/satisfiability/ubelos/mod.rs
Stored excerpt truncated: tig-algorithms/src/satisfiability/ubelos/sp_bcp.rs
Stored excerpt truncated: tig-algorithms/src/satisfiability/ubelos/tekinon.rs
```

```json
{
  "branch": "satisfiability/ubelos",
  "head": "7d5689179c03505d9d5a7db171576f81b50738d4",
  "previous_head": "7d5689179c03505d9d5a7db171576f81b50738d4",
  "changed_files": [
    "tig-algorithms/src/satisfiability/ubelos/README.md",
    "tig-algorithms/src/satisfiability/ubelos/mod.rs",
    "tig-algorithms/src/satisfiability/ubelos/sp_bcp.rs",
    "tig-algorithms/src/satisfiability/ubelos/tekinon.rs"
  ],
  "removed_files": [],
  "source_fingerprint": "5d563f12e2f84ec54e7e"
}
```

## Sakana AI — Core War / Digital Red Queen

Competitive assembly-program research framework. No continuously operated public submission leaderboard has been verified.

- **[drq-code](<https://github.com/SakanaAI/drq>)** (standard): ok.
  {"baseline": false, "changes": 0, "commit": "6b2f4459f9dc53f3e533ed5f1263129df71067d7", "depth": "standard", "diffs_attempted": 0, "diffs_omitted_by_limit": 0, "files": 653}
- **[drq-project](<https://pub.sakana.ai/drq/>)** (standard): ok.
  {"baseline": false, "characters": 44337, "embedded_json_blocks": 0, "javascript_evaluated": false, "linked_resources": 18}
- **[core-war-papers](<https://arxiv.org>)** (standard): ok.
  {"baseline": false, "cutoff": "2026-12-01T09:14:59.741092Z", "pages": 1, "papers_observed": 1, "seed_papers": 1}

Keine neuen Ereignisse erfasst. Quellenstatus oben beachten.

## Sakana AI — Sudoku-Bench research and status

The official repository currently marks Sudoku-Bench discontinued; watch for status changes, benchmark updates and new research.

- **[sudoku-repository](<https://github.com/SakanaAI/Sudoku-Bench>)** (deep): ok.
  {"baseline": false, "changes": 0, "commit": "48fd26702ecedbecfe1ffdd3edc91a346c1137e8", "depth": "deep", "diffs_attempted": 0, "diffs_omitted_by_limit": 0, "files": 1}
- **[sudoku-project](<https://pub.sakana.ai/sudoku/>)** (light): ok.
  {"baseline": false, "characters": 8635, "embedded_json_blocks": 0, "javascript_evaluated": false, "linked_resources": 26}
- **[sudoku-papers](<https://arxiv.org>)** (light): ok.
  {"baseline": false, "cutoff": "2026-12-01T09:15:04.888940Z", "pages": 1, "papers_observed": 4, "seed_papers": 1}

### EvoReasoner: Geometry Guided Expert Specialization for Recursive Reasoning

Typ: paper_published · Quelle: sudoku-papers
Erfasst: 2026-12-04T16:07:42+00:00
Veröffentlicht: 2026-12-03T04:56:58Z
Aktualisiert: 2026-12-03T04:56:58Z

[Originalquelle](<https://arxiv.org/abs/2612.04990v1>)

Recursive reasoning models extend computation by repeatedly applying shared parameters, yet a single shared transition function must serve solved inputs and unresolved hard instances alike. Adapting parameters to those unresolved instances while preserving fast early inference requires a common signal that both selects a specialist's training population and triggers that specialist on new inputs. We introduce EvoReasoner, a geometry guided expert cascade that uses recurrent classification token (CLS) representations as this shared operational interface. At an intermediate recurrent checkpoint, principal component analysis and binary K means partition CLS states into two clusters, which training correctness labels identify as success enriched and failure enriched regions. Each successor expert inherits its parent's parameters, doubles the maximum recurrent step budget, and fine tunes on the failure enriched training subset with a one sided alignment objective referenced to the parent's success enriched states. At inference, each nonterminal expert projects its intermediate CLS state onto the frozen partition to complete the instance locally or forward it to the next specialist. Across Sudoku Extreme, N-Queens, Nonogram, Maze Hard, and Graph Coloring, EvoReasoner improves exact match accuracy over standalone Tiny Recursive Model (TRM) baselines. On Sudoku Extreme, the three expert cascade reaches 95.78% exact match at 28.76 mean executed recurrent steps, improving on standalone TRM-64 by 9.45 percentage points while using 55.06% fewer steps than a flat 64 step execution. Component controls and frozen expert router comparisons isolate the contributions of subset fine tuning, geometric routing, and conditional expert retention.

```json
{
  "paper_id": "2612.04990",
  "version": 1,
  "updated": "2026-12-03T04:56:58Z",
  "authors": [
    "Haowen Chen",
    "Han Li",
    "Junyu Zhong",
    "Guozhang Chen"
  ],
  "previous_version": null
}
```

### Loopholing All the Way: Language Modeling with pure Self-Conditioning

Typ: paper_discovered · Quelle: sudoku-papers
Erfasst: 2026-12-04T16:07:42+00:00
Veröffentlicht: 2026-10-21T17:25:08Z
Aktualisiert: 2026-12-03T18:11:41Z

[Originalquelle](<https://arxiv.org/abs/2610.30068v4>)

Recent Diffusion Language Models (DLMs) use Self-Conditioning (SC), or Loopholing, to improve their performance. While SC is traditionally seen as an auxiliary heuristic, its empirical success raises the question: can a continuous generative model be based purely on Self-Conditioning? We answer affirmatively with LAW (``Loopholing All the Way''), which propagates the Expected Embedding under the denoiser's prediction across steps, decoding the tokens once, at the end. On Sudoku, LAW outperforms previous Discrete and Continuous Diffusion Models, including Loopholing Discrete Diffusion. On Maze, LAW is the most accurate from 2 to 64 NFE. After training on TinyGSM and sampling at temperature 1 with 1024 NFE, LAW solves 42.2% of GSM8K problems against 34.5% for uniform Loopholing Discrete Diffusion. Additionally, fine-tuning a pre-trained Uniform Diffusion Model (Duo) with LAW increases its accuracy from 17.2% to 48.1%. Finally, on OpenWebText, LAW pushes the Pareto frontier and approaches Autoregressive Models (ARMs) with 64 NFE. Find our code at https://github.com/ilievanadezhda/law.

```json
{
  "paper_id": "2610.30068",
  "version": 4,
  "updated": "2026-12-03T18:11:41Z",
  "authors": [
    "Adrien Deschenaux",
    "Nadezhda Ilieva",
    "Justin Deschenaux",
    "Manuel Madeira",
    "Dorina Thanou",
    "Aurélien Lucchi",
    "Antonio Orvieto",
    "Caglar Gulcehre",
    "Pascal Frossard"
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
  {"baseline": false, "cutoff": "2026-12-01T09:15:13.446439Z", "pages": 1, "papers_observed": 4, "seed_papers": 4}

Keine neuen Ereignisse erfasst. Quellenstatus oben beachten.

