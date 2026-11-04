# Version and provenance

The evidence revision is dated **3 November 2026**. Its repository publication is **v2026.11.04**, dated **4 November 2026**.

[Versioned repository](https://github.com/JingSu0627/epoxy-ml-evidence-map/tree/v2026.11.04) · [Release](https://github.com/JingSu0627/epoxy-ml-evidence-map/releases/tag/v2026.11.04) · [Machine-readable manifest](../release_manifest.json)

## Files supporting this version

| File | Role |
|---|---|
| [evidence.xlsx](../evidence.xlsx) | Authoritative 121-study, 34-field evidence table and coding guide |
| [Correction workbook](../revisions/Evidence_Table_Corrections_for_Reviewers_2026-11-03.xlsx) | 17 revision categories and 411 issue records covering all 121 studies |
| [Evidence CSV](../data/evidence.csv) and [JSON](../data/evidence.json) | Exact evidence-table values exported for inspection and analysis |
| [Recomputed summaries](statistical_summary.md) and [summary JSON](../data/summary_counts.json) | Frequencies, denominators and unresolved states computed from the published workbook |
| [Revision summary](../revisions/revision_summary.md) and [correction CSV](../revisions/study_level_changes.csv) | Browser-readable views of the correction workbook |
| [Reproduction script](../scripts/reproduce.py) | Read-only verification and optional regeneration of derived files |

The Git tag identifies the repository snapshot; file-level SHA-256 values are recorded in the manifest. GitHub release assets provide the same two workbooks. No DOI is assigned by this repository publication.

## Supplied sources and publication metadata

| Supplied source | SHA-256 |
|---|---|
| `11.3_2_Epoxy_ML_Study_Level_Evidence_Map.xlsx` | `f2e68c0c290ec9ad2e0978d26adf4da0ef55ea116d1b5ac6a8bb731edf2b0a04` |
| `Evidence_Table_Corrections_for_Reviewers_2026-11-03.xlsx` | `93f559dbca3adf36a5ddfefb4ffe87b0aa6b32bf830237f2c4de85085cc11d48` |

Publication changes are confined to four metadata cells:

- Evidence workbook, `Coding guide!D58`: replace the version placeholder with the release identifier, publication date and release URL.
- Correction workbook, `Revision summary!B5`: identify the published evidence file as `evidence.xlsx`.
- Correction workbook, `Revision summary!B35`: record the SHA-256 of that published file.
- Correction workbook, `Study-level changes!A4`: use the published evidence filename.

All 121 × 34 evidence-table values, scientific coding, summary values, correction entries and cell styles remain equal to the supplied files. Unaffected XLSX package parts are byte-identical. The different published file hashes reflect these documented metadata changes. This publication does not add a new full-text review or model-execution claim.

## Relationship to the previous public workbook

The previous public version is commit [`a089912b27b806d7ab3a434bbea909f6a1c57849`](https://github.com/JingSu0627/epoxy-ml-evidence-map/tree/a089912b27b806d7ab3a434bbea909f6a1c57849). Its [evidence workbook](https://github.com/JingSu0627/epoxy-ml-evidence-map/blob/a089912b27b806d7ab3a434bbea909f6a1c57849/evidence.xlsx) has SHA-256 `7e7d83f6c1474fba6eec4cf70d47ef0c478b14d6dea10705fd43698bc44703ae`.

The correction workbook compares against `Epoxy_ML_Study_Level_Evidence_Map.xlsx`, SHA-256 `45a5b71d8c9c4a03c0f0f04ac5c0ac2f0e2b5dfe43a8ec9a7590eefd6977c503`. Its 27 columns contain `Study ID` plus 26 scientific evidence fields. The previous GitHub workbook contains the same 26 scientific fields plus four PDF-management columns, for 30 columns in total. Direct comparison found **all 3,146 scientific values identical** between these baselines. The EML identifiers were also checked against the companion access index.

Thus, “27 to 34 fields” in the correction summary describes the comparison workbooks, while “30 to 34 fields” describes the public evidence-file replacement. Both refer to the same previous scientific extraction. PDF access and licensing records remain in the companion access index and PDF manifest.

## Verification and remaining scope

Repository verification checks stable identifiers, 118 + 3 record origins, all controlled values, the coding-guide counts, 1,280 correction-to-evidence value/set comparisons, all generated exports, file hashes, PDF checksums and relative documentation links. Changed workbook metadata was rendered and inspected. The checks establish correspondence among the supplied revision and its publication files; they do not independently reproduce the studies' learning models.

The evidence retains **28 Unclear fields in 17 studies**, **nine NR tier assignments** and **two NA tier assignments**. Source-specific limitations remain in the study records. The historical literature-search and selection section in the README is preserved verbatim from the preceding public version. Its SHA-256 is stored in the manifest; the current per-study origin assignments are available in the revised evidence table.

Use **v2026.11.04** consistently when referring to this evidence map in the manuscript, figures, supporting information and response letter. Changes to those submission documents are outside this repository publication.
