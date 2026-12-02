# Version and provenance

Release v2026.12.02 contains the evidence revision dated 2 December 2026. The November snapshot is archived as [v2026.11.04](https://github.com/JingSu0627/epoxy-ml-evidence-map/releases/tag/v2026.11.04).

[Versioned repository](https://github.com/JingSu0627/epoxy-ml-evidence-map/tree/v2026.12.02) · [Release](https://github.com/JingSu0627/epoxy-ml-evidence-map/releases/tag/v2026.12.02) · [Machine-readable manifest](../release_manifest.json)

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

## December revision and source workbooks

The published evidence workbook uses the layout and styles of [v2026.11.04](https://github.com/JingSu0627/epoxy-ml-evidence-map/releases/tag/v2026.11.04). The author-supplied R3 workbook provided the revised column label and the EML-012 adjudication wording. The published corrections workbook uses the November release copy as its source.

| Source workbook | SHA-256 |
|---|---|
| `SI_Epoxy_ML_Study_Level_Evidence_Map_R3.xlsx` (author-supplied R3 evidence workbook) | `ae66de45b934a8a41537ab7a1b42a1dafc1b3f7032fdff74b2737728f5be2e52` |
| [`evidence.xlsx` from v2026.11.04](https://github.com/JingSu0627/epoxy-ml-evidence-map/blob/v2026.11.04/evidence.xlsx) | `30380626d45927e79b76dd465f5a19ff220665c42b5c29edcd31e0a4dd1324e3` |
| [Correction workbook from v2026.11.04](https://github.com/JingSu0627/epoxy-ml-evidence-map/blob/v2026.11.04/revisions/Evidence_Table_Corrections_for_Reviewers_2026-11-03.xlsx) | `5015a39e65509721d478f3c8d7d0848907befb4d035edc5d88056288d78e4dca` |

- `Evidence table!W1` and the Excel table column were renamed from `External validation` to `Qualifying independent evaluation`. `Evidence table!AF13` uses the new label in the EML-012 note.
- `Coding guide!A26` and `A76` use the new label. `B58:D58` record the new version.
- `Revision summary!B35` contains the SHA-256 of the current `evidence.xlsx`. The workbook retains all 411 November correction records and their original wording.

The 121 study records retain their scientific values, controlled codes and assigned tiers. The 35 positive records in column W are counted independently of the seven assignments to Tier 4B (Independent external validation). The CSV and JSON exports use `Qualifying independent evaluation` as the column or key name. The evidence JSON declares schema version `3.0` to identify this key change.

## Baselines for the November correction workbook

The September public version predating the November release is available at commit [`a089912b27b806d7ab3a434bbea909f6a1c57849`](https://github.com/JingSu0627/epoxy-ml-evidence-map/tree/a089912b27b806d7ab3a434bbea909f6a1c57849). Its [evidence workbook](https://github.com/JingSu0627/epoxy-ml-evidence-map/blob/a089912b27b806d7ab3a434bbea909f6a1c57849/evidence.xlsx) has SHA-256 `7e7d83f6c1474fba6eec4cf70d47ef0c478b14d6dea10705fd43698bc44703ae`.

The baseline used by the correction workbook is `Epoxy_ML_Study_Level_Evidence_Map.xlsx`, SHA-256 `45a5b71d8c9c4a03c0f0f04ac5c0ac2f0e2b5dfe43a8ec9a7590eefd6977c503`. It has 27 columns: `Study ID` and 26 scientific evidence fields. The previous GitHub workbook has those same 26 fields and four PDF-management columns, giving 30 columns. All 3,146 values in the scientific fields match between the two baselines. The EML identifiers were also checked against the access index.

The change from 27 to 34 fields therefore describes the workbooks used in the correction comparison; the change from 30 to 34 fields describes the public evidence-file replacement. Both use the same original scientific extraction. PDF access and licensing records remain in the access index and PDF manifest.

## Verification and limitations

The reproduction script verifies study identifiers, record origins, controlled values and coding-guide counts. It also checks 1,280 comparisons between the November correction entries and evidence-table values or sets, the generated exports, the protected literature-search section and all file hashes in the current manifest. These checks cover publication consistency.

The evidence retains 28 Unclear fields in 17 studies, nine NR tier assignments and two NA tier assignments. The study records explain the remaining limitations. The README's literature-search and selection section retains the exact text of the preceding public version, with its SHA-256 recorded in the manifest. The revised evidence table gives the current origin assignment for each study.

Use v2026.12.02 when citing the revised evidence map.
