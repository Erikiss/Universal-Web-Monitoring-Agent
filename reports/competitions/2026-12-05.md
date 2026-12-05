# Competition Tracer — 2026-12-05

Letzter Check: 2026-12-05T16:27:56+00:00 · Heute erfasst: 4 · Aus früheren Tagen zur Zustellung übernommen: 0 · Fehler: 1

Tägliche Momentaufnahme; keine vollständige Blockhistorie und keine Ausführung eingereichten Codes.

**Unvollständiger Check: Fehler sind keine Entwarnung.**

## The Innovation Game

Live algorithm submissions, public source branches and protocol status. Daily snapshots are not a replay of every blockchain block.

- **[tig-live](<https://github.com/tig-foundation/tig-monorepo>)** (deep): unvollständig.
  {"baseline": false, "baseline_content_uninspected": 234, "block_height": 1456934, "block_id": "6fddc10dc8376138481014b672f99686", "coverage": "daily block snapshot; not an exhaustive block history", "depth": "deep", "pending_sources": 171, "public_branches": 755, "records": 828, "round": 145, "source_checks": 30, "source_coverage": "partial: pending branches are retained for later runs", "source_errors": 0}
  Fehler: TIG source coverage incomplete: 171 branches pending after 30 checks (max_source_checks=30); no pending source snapshot was advanced
- **[tig-papers](<https://arxiv.org>)** (deep): ok.
  {"baseline": false, "cutoff": "2026-12-02T16:08:45.823639Z", "pages": 1, "papers_observed": 0, "seed_papers": 0}

### TIG sat_tailwalk_v8: merged

Typ: submission · Quelle: tig-live
Erfasst: 2026-12-05T16:27:56+00:00

[Originalquelle](<https://github.com/tig-foundation/tig-monorepo/tree/satisfiability/sat_tailwalk_v8/tig-algorithms/>)

Adoption: 13.28% → 5.13%

```json
{
  "record_kind": "code",
  "algorithm_id": "c001_a137",
  "stage": "merged",
  "state": {
    "block_confirmed": 1401105,
    "round_submitted": 139,
    "round_pushed": 141,
    "round_active": 143,
    "round_merged": 145,
    "banned": false
  },
  "details": {
    "name": "sat_tailwalk_v8",
    "player_id": "0xe992838015d546a41fb5cdf3259e3b0ac2d8f94f",
    "challenge_id": "c001",
    "algorithm_id": null,
    "fee_paid": "10000000000000000000"
  },
  "adoption": 0.05125714513956981,
  "compile_success": true,
  "block_id": "6fddc10dc8376138481014b672f99686",
  "height": 1456934,
  "public": true
}
```

### TIG talos: active

Typ: submission · Quelle: tig-live
Erfasst: 2026-12-05T16:27:56+00:00

[Originalquelle](<https://github.com/tig-foundation/tig-monorepo/tree/satisfiability/talos/tig-algorithms/>)

Adoption: 31.55% → 40.67%

```json
{
  "record_kind": "code",
  "algorithm_id": "c001_a142",
  "stage": "active",
  "state": {
    "block_confirmed": 1421241,
    "round_submitted": 141,
    "round_pushed": 143,
    "round_active": 145,
    "round_merged": null,
    "banned": false
  },
  "details": {
    "name": "talos",
    "player_id": "0xe992838015d546a41fb5cdf3259e3b0ac2d8f94f",
    "challenge_id": "c001",
    "algorithm_id": null,
    "fee_paid": "10000000000000000000"
  },
  "adoption": 0.40665495928287126,
  "compile_success": true,
  "block_id": "6fddc10dc8376138481014b672f99686",
  "height": 1456934,
  "public": true
}
```

### TIG blitz2_panther: submitted

Typ: submission · Quelle: tig-live
Erfasst: 2026-12-05T16:27:56+00:00

[Originalquelle](<https://docs.tig.foundation/innovators/code-submission>)

Newly observed submission

```json
{
  "record_kind": "code",
  "algorithm_id": "c007_a075",
  "stage": "submitted",
  "state": {
    "block_confirmed": 1455958,
    "round_submitted": 145,
    "round_pushed": 147,
    "round_active": 149,
    "round_merged": null,
    "banned": false
  },
  "details": {
    "name": "blitz2_panther",
    "player_id": "0xa75ef646c604bd66179b901e66c4e72610f3e9e5",
    "challenge_id": "c007",
    "algorithm_id": null,
    "fee_paid": "10000000000000000000"
  },
  "adoption": null,
  "compile_success": true,
  "block_id": "6fddc10dc8376138481014b672f99686",
  "height": 1456934,
  "public": false
}
```

### TIG source updated: vector_search/daripal_ptx_v2

Typ: source · Quelle: tig-live
Erfasst: 2026-12-05T16:27:56+00:00

[Originalquelle](<https://github.com/tig-foundation/tig-monorepo/tree/8993e3868d9b1f4ed07f265ccfc33a2370a96874/tig-algorithms>)

```text
3 added/changed source files; 0 removed; 3 source files total.
README metadata (author supplied):
* **Challenge Name:** vector_search
* **Algorithm Name:** daripal_ptx_v2
* **Identity of Submitter:** ubelai
* **Identity of Creator of Algorithmic Method:** null
* **Unique Algorithm Identifier (UAI):** null
Stored excerpt truncated: tig-algorithms/src/vector_search/daripal_ptx_v2/kernels.cu
Stored excerpt truncated: tig-algorithms/src/vector_search/daripal_ptx_v2/mod.rs
```

```json
{
  "branch": "vector_search/daripal_ptx_v2",
  "head": "8993e3868d9b1f4ed07f265ccfc33a2370a96874",
  "previous_head": "8993e3868d9b1f4ed07f265ccfc33a2370a96874",
  "changed_files": [
    "tig-algorithms/src/vector_search/daripal_ptx_v2/README.md",
    "tig-algorithms/src/vector_search/daripal_ptx_v2/kernels.cu",
    "tig-algorithms/src/vector_search/daripal_ptx_v2/mod.rs"
  ],
  "removed_files": [],
  "source_fingerprint": "15e86811c83e8e4e7ec2"
}
```

## Sakana AI — Core War / Digital Red Queen

Competitive assembly-program research framework. No continuously operated public submission leaderboard has been verified.

- **[drq-code](<https://github.com/SakanaAI/drq>)** (standard): ok.
  {"baseline": false, "changes": 0, "commit": "6b2f4459f9dc53f3e533ed5f1263129df71067d7", "depth": "standard", "diffs_attempted": 0, "diffs_omitted_by_limit": 0, "files": 653}
- **[drq-project](<https://pub.sakana.ai/drq/>)** (standard): ok.
  {"baseline": false, "characters": 44337, "embedded_json_blocks": 0, "javascript_evaluated": false, "linked_resources": 18}
- **[core-war-papers](<https://arxiv.org>)** (standard): ok.
  {"baseline": false, "cutoff": "2026-12-02T16:09:02.372777Z", "pages": 1, "papers_observed": 1, "seed_papers": 1}

Keine neuen Ereignisse erfasst. Quellenstatus oben beachten.

## Sakana AI — Sudoku-Bench research and status

The official repository currently marks Sudoku-Bench discontinued; watch for status changes, benchmark updates and new research.

- **[sudoku-repository](<https://github.com/SakanaAI/Sudoku-Bench>)** (deep): ok.
  {"baseline": false, "changes": 0, "commit": "48fd26702ecedbecfe1ffdd3edc91a346c1137e8", "depth": "deep", "diffs_attempted": 0, "diffs_omitted_by_limit": 0, "files": 1}
- **[sudoku-project](<https://pub.sakana.ai/sudoku/>)** (light): ok.
  {"baseline": false, "characters": 8635, "embedded_json_blocks": 0, "javascript_evaluated": false, "linked_resources": 26}
- **[sudoku-papers](<https://arxiv.org>)** (light): ok.
  {"baseline": false, "cutoff": "2026-12-02T16:09:25.668907Z", "pages": 1, "papers_observed": 3, "seed_papers": 1}

Keine neuen Ereignisse erfasst. Quellenstatus oben beachten.

## Assembly, program evolution and artificial life

Related research, including Google's Paradigms of Intelligence team; these publications are not Sakana competition entries.

- **[google-poi-publications](<https://github.com/paradigms-of-intelligence/.github>)** (deep): ok.
  {"baseline": false, "changes": 0, "commit": "836952fa24feaf492c3c4e7d9c063267a0a1b75a", "depth": "deep", "diffs_attempted": 0, "diffs_omitted_by_limit": 0, "files": 1}
- **[google-computational-life-code](<https://github.com/paradigms-of-intelligence/cubff>)** (light): ok.
  {"baseline": false, "changes": 0, "commit": "f212e849027c98fcf4b242eccfb5fed435223e23", "depth": "light", "diffs_attempted": 0, "diffs_omitted_by_limit": 0, "files": 60}
- **[assembly-alife-papers](<https://arxiv.org>)** (light): ok.
  {"baseline": false, "cutoff": "2026-12-02T16:09:46.343185Z", "pages": 1, "papers_observed": 4, "seed_papers": 4}

Keine neuen Ereignisse erfasst. Quellenstatus oben beachten.

