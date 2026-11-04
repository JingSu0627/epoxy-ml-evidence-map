# Version and provenance

Release v2026.11.04, published on 4 November 2026, contains the evidence revision dated 3 November 2026.

[Versioned repository](https://github.com/JingSu0627/epoxy-ml-evidence-map/tree/v2026.11.04) · [Release](https://github.com/JingSu0627/epoxy-ml-evidence-map/releases/tag/v2026.11.04) · [Machine-readable manifest](../release_manifest.json)

## Release files

| File | Role |
|---|---|
| [evidence.xlsx](../evidence.xlsx) | Evidence table covering 121 studies in 34 fields, with the coding guide |
| [Correction workbook](../revisions/Evidence_Table_Corrections_for_Reviewers_2026-11-03.xlsx) | 17 revision categories and 411 issue records covering all 121 studies |
| [Evidence CSV](../data/evidence.csv) and [JSON](../data/evidence.json) | Exact evidence-table values exported for inspection and analysis |
| [Statistical summaries](statistical_summary.md) and [summary JSON](../data/summary_counts.json) | Frequencies calculated from the published workbook, with denominators and unresolved statuses |
| [Revision summary](../revisions/revision_summary.md) and [correction CSV](../revisions/study_level_changes.csv) | Correction records that can be read directly on GitHub |
| [Reproduction script](../scripts/reproduce.py) | Checks the files without changing them, with an option to regenerate the exports |

The Git tag identifies the repository snapshot, and the manifest records each file's SHA-256 value. The two workbooks attached to the GitHub release are identical to those in the tagged repository. This release has no DOI.

The verification instructions apply to that tagged snapshot. Later wording edits on the current branch leave the release files and their checksums unchanged.

## Source workbooks and publication metadata

| Supplied source | SHA-256 |
|---|---|
| `11.3_2_Epoxy_ML_Study_Level_Evidence_Map.xlsx` | `f2e68c0c290ec9ad2e0978d26adf4da0ef55ea116d1b5ac6a8bb731edf2b0a04` |
| `Evidence_Table_Corrections_for_Reviewers_2026-11-03.xlsx` | `93f559dbca3adf36a5ddfefb4ffe87b0aa6b32bf830237f2c4de85085cc11d48` |

The published workbooks differ from the supplied source files in four metadata cells:

- Evidence workbook, `Coding guide!D58`: the version placeholder was replaced with the release identifier, publication date and URL.
- Correction workbook, `Revision summary!B5`: the published evidence file was named `evidence.xlsx`.
- Correction workbook, `Revision summary!B35`: the SHA-256 was updated to match the published evidence file.
- Correction workbook, `Study-level changes!A4`: the reference was updated to use the published evidence filename.

All 121 × 34 evidence-table values, scientific codes, summary values, correction entries and cell styles are unchanged. Unaffected parts of the XLSX files are identical byte for byte. The metadata edits account for the different published file hashes. Publication involved no additional full-text review or execution of the studies' models.

## Comparison with the previous public workbook

The preceding public version is available at commit [`a089912b27b806d7ab3a434bbea909f6a1c57849`](https://github.com/JingSu0627/epoxy-ml-evidence-map/tree/a089912b27b806d7ab3a434bbea909f6a1c57849). Its [evidence workbook](https://github.com/JingSu0627/epoxy-ml-evidence-map/blob/a089912b27b806d7ab3a434bbea909f6a1c57849/evidence.xlsx) has SHA-256 `7e7d83f6c1474fba6eec4cf70d47ef0c478b14d6dea10705fd43698bc44703ae`.

The baseline used by the correction workbook is `Epoxy_ML_Study_Level_Evidence_Map.xlsx`, SHA-256 `45a5b71d8c9c4a03c0f0f04ac5c0ac2f0e2b5dfe43a8ec9a7590eefd6977c503`. It has 27 columns: `Study ID` and 26 scientific evidence fields. The previous GitHub workbook has those same 26 fields and four PDF-management columns, giving 30 columns. All 3,146 values in the scientific fields match between the two baselines. The EML identifiers were also checked against the access index.

The change from 27 to 34 fields therefore describes the workbooks used in the correction comparison; the change from 30 to 34 fields describes the public evidence-file replacement. Both use the same original scientific extraction. PDF access and licensing records remain in the access index and PDF manifest.

## Verification and limitations

Checks on the release covered stable identifiers, the 118 + 3 record origins, controlled values and coding-guide counts. They also covered 1,280 comparisons between correction entries and evidence-table values or sets, along with all exports, file hashes, PDF checksums and relative documentation links. The edited workbook metadata was rendered and visually inspected. These checks confirm agreement between the supplied revision and the published files; they do not independently reproduce the studies' models.

The evidence retains 28 Unclear fields in 17 studies, nine NR tier assignments and two NA tier assignments. The study records explain the remaining limitations. The README's literature-search and selection section retains the exact text of the preceding public version, with its SHA-256 recorded in the manifest. The revised evidence table gives the current origin assignment for each study.

Refer to v2026.11.04 in the manuscript, figures, supporting information and response letter when using this evidence map. This repository publication does not include changes to those submission documents.
