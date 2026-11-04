# Epoxy-ML Evidence Map

Study-level evidence supporting *Machine Learning for Epoxy Materials: Data Representation, Model Reliability, and Applications*.

**121 studies · 34 evidence fields · Revision dated 3 November 2026 · [Release v2026.11.04](https://github.com/JingSu0627/epoxy-ml-evidence-map/releases/tag/v2026.11.04)**

## Download and inspect

| Resource | Contents |
|---|---|
| **[Download evidence.xlsx](https://github.com/JingSu0627/epoxy-ml-evidence-map/raw/refs/heads/main/evidence.xlsx)** | Current evidence table and coding guide; one row per study |
| **[Download the correction workbook](https://github.com/JingSu0627/epoxy-ml-evidence-map/raw/refs/heads/main/revisions/Evidence_Table_Corrections_for_Reviewers_2026-11-03.xlsx)** | 17 revision areas and 411 detailed issue records covering 121 studies |
| [Coding guide](docs/coding_guide.md) | Field definitions, validation tiers, evidence statuses and adjudication procedure |
| [Recomputed statistical summaries](docs/statistical_summary.md) | Model families, assigned tiers, validation/UQ/availability counts and denominators |
| [Revision summary](revisions/revision_summary.md) | Main changes and their interpretation, with links to supporting records |
| [Evidence CSV](data/evidence.csv) · [Evidence JSON](data/evidence.json) · [Correction CSV](revisions/study_level_changes.csv) | Values exported directly from the two published workbooks |
| [Full-text access index](docs/full_text_access.md) · [Licensed PDFs (42)](public_pdfs/README.md) | Companion access and licensing records |
| [Version and provenance](docs/version_and_provenance.md) · [Publication manifest](release_manifest.json) | Source-file identities, publication changes and SHA-256 checksums |

Use the [versioned release](https://github.com/JingSu0627/epoxy-ml-evidence-map/releases/tag/v2026.11.04) when citing the data; the `main` download links above follow the current repository version.

## Scope and revision

The map covers machine learning for epoxy-material property prediction, state assessment, formulation and process optimization, and simulation acceleration. The revised workbook retains the 121-study corpus and separates evaluation boundaries, prospective evidence generation, experimental feedback and uncertainty assessment.

The 3 November revision adds dedicated evidence locators and adjudication notes. The correction workbook records substantive recoding, field separation, reporting-status clarification and selected descriptive corrections. Its 411 entries are not 411 independent scientific errors. [Version provenance](docs/version_and_provenance.md) explains the original 27-column comparison baseline and the preceding 30-column public workbook.

The following search-status section is retained verbatim from the preceding public version. Current study identifiers and record-origin assignments are provided in the revised evidence table; this publication does not reconstruct unavailable historical search or screening records.

## Literature search and selection status

This repository is a structured evidence map, not by itself evidence of a fully reproducible systematic review. The manuscript must explicitly identify its review type and support any claim of comprehensive coverage with the actual search and screening records.

The previous README reported the following search history. These details are retained as **author-reported information requiring confirmation against the original search records**, because the workbook contains included studies rather than a search or screening log.

| Item | Previously reported information | Verification status |
|---|---|---|
| Databases | Web of Science and Scopus | Search exports and database-specific queries are not supplied here |
| Publication window | 2010-2026 | Citation years in the workbook span this range; this does not verify the search limits |
| Final search date | 2026-06-30 | Exact execution date and search history require confirmation |
| Language and document types | English-language articles and reviews | The current corpus also contains conference-labelled records; actual eligibility rules and any exceptions require clarification |
| Database records retrieved | 465 | Not independently reconstructable from the included-study table |
| Duplicate records removed | 192 | Deduplication keys, procedure, and record-level decisions are not supplied |
| Unique records screened | 273 | Screening-stage log is not supplied |
| Records excluded | 155 | Title/abstract and full-text stages, exclusion reasons, and counts are not separated |
| Included from database set | 118 | Record-level origin is not encoded in the workbook |
| Additional studies | 3 | Identities, discovery route, dates, and screening decisions require confirmation |
| Final corpus | 121 | Verified as 121 populated study rows in `Evidence table` |

The reported arithmetic is consistent: `465 - 192 = 273`, `273 - 155 = 118`, and `118 + 3 = 121`. Arithmetic consistency does not establish that the search or screening history is reproducible.

Before describing the search as reproducible, provide the complete executed query for each database, searched fields, platform/collection, exact search date, date/language/document-type filters, deduplication procedure, inclusion and exclusion criteria, stage-specific screening counts and reasons, and the procedure actually used to resolve uncertain cases. Also reconcile the three additional records with the original search cutoff. Do not reconstruct historical search strings or screening decisions from the final corpus alone.

## Study identification and evidence fields

`Study ID` supplies stable identifiers EML-001–EML-121. `Record origin` distinguishes 118 database-identified records from EML-119, EML-120 and EML-121, the three reviewer-recommended additions. Their full citations are in the workbook. Match the evidence, corrections, access index and PDF manifest by `Study ID`; spreadsheet row numbers are version-specific locators.

| Columns | Content |
|---|---|
| A–C | Study ID, citation and record origin |
| D–L | Epoxy system, study data source, record/formulation/specimen counts, inputs, targets, representations and model types |
| M–S | Splitting, optimization, metrics, uncertainty, validation, experiments and data/code availability |
| T–V | Controlled model families, split units and assigned summary tier |
| W–Z | External validation, prospective experimental validation, prospective computational validation and closed-loop experimental design |
| AA–AC | Predictive uncertainty quantified, used in decisions, and evaluated for calibration/coverage |
| AD–AE | Public paired-data and study-specific code/model-implementation availability |
| AF–AH | Validation locators, UQ locators, and coding notes/adjudication |

The [coding guide](docs/coding_guide.md) lists all 34 exact field names and criteria. PDF-management information remains in the [access index](docs/full_text_access.md) and [PDF manifest](public_pdfs/manifest.json).

## Counts and interpretation

Model-family counts use **120 model/analysis studies**, excluding EML-022 (`No standalone predictor`). Each study can belong to several families. Assigned-tier and attribute frequencies use the **full 121-study corpus**, retaining NR, NA and unresolved entries.

| Model family | Studies | % of 120 |
|---|---:|---:|
| Neural networks | 77 | 64.2% |
| Tree-based models | 48 | 40.0% |
| Kernel methods | 35 | 29.2% |
| Linear/regularized regression | 53 | 44.2% |
| Unsupervised methods | 7 | 5.8% |
| Other | 17 | 14.2% |

These are **237 study-family memberships**. The [complete statistical summary](docs/statistical_summary.md) reports every tier and every controlled-field status.

| Attribute | Studies coded Yes | % of 121 |
|---|---:|---:|
| External validation | 35 | 28.9% |
| Prospective experimental validation | 28 | 23.1% |
| Prospective computational validation | 7 | 5.8% |
| Closed-loop experimental design | 8 | 6.6% |
| Predictive uncertainty quantified | 20 | 16.5% |
| Uncertainty used for decision-making | 14 | 11.6% |
| Uncertainty calibration or coverage evaluated | 0 | 0.0% |
| Public data | 48 | 39.7% |
| Public code | 9 | 7.4% |

Validation and UQ attributes can overlap. The assigned tier provides one summary category per study under the stated precedence rule; it is not a single quality score. In particular, **35 external-validation positives** differ from **seven Tier 4B assignments**. New computational tests are distinguished from measurements of model-selected candidates, and uncertainty computation is distinguished from decision use and calibration evaluation.

The evidence retains **28 Unclear fields across 17 studies**, **nine NR tier assignments** and **two NA tier assignments**. `No`, `Not reported`, `Unclear` and `NA` have distinct definitions. Calibration/coverage is `Not reported` for 119 studies and `NA` for two; the zero-positive count is limited to the reviewed evidence. [Unresolved-field records](data/unresolved_fields.csv) retain the study-specific notes and source locators.

## Evidence traceability and corrections

The [revision summary](revisions/revision_summary.md) links the main changes to the revised fields. The detailed correction workbook and CSV retain old records, revised records, reasons, evidence locations and change types. Examples central to the validation and UQ reconciliation include:

- **EML-086, Liu et al. (2024):** repeated experimental feedback supports Tier 6 and the experimental closed-loop flag; the uncertainty record states the scope of the linked surrogate implementation.
- **EML-109, Albuquerque et al. (2024), and EML-110, Rothenhäusler et al. (2024):** predictive uncertainty and its use in acquisition or sampling are recorded separately from calibration/coverage evaluation.
- **EML-001, Jafari et al. (2026):** external validation and prospective experimental testing are both recorded as positive attributes.
- **EML-115, Shafe et al. (2024):** prospective computational testing is recorded separately from laboratory candidate testing.
- **EML-087, Jin et al. (2020):** the validation and experimental-verification descriptions identify the tested target and the role of the reported experiments.

The extraction and adjudication procedure is documented in the coding guide. Repository checks reconcile the supplied evidence table, guide, correction records and exports. Source-specific uncertainty remains explicit, and model-code availability does not imply successful model execution or reproduction.

## Reproduce the summaries

Python 3.10 or later and `openpyxl` are required. From the repository directory:

```bash
python -m pip install -r requirements.txt
python scripts/reproduce.py
```

The default command is read-only. It checks study identifiers and origins, coding-guide totals, controlled fields, correction-to-evidence correspondence, generated exports, publication hashes and preservation of the search-status section.

To regenerate the derived CSV, JSON and Markdown views from the workbooks:

```bash
python scripts/reproduce.py --write
```

Neither command recodes or saves an Excel workbook. A new evidence revision requires a new reviewed publication manifest and version; editing a workbook alone does not update the frozen publication checksums.

## Version and access

The manuscript-supporting repository version is **[v2026.11.04](https://github.com/JingSu0627/epoxy-ml-evidence-map/tree/v2026.11.04)**, published on **4 November 2026**. The [release page](https://github.com/JingSu0627/epoxy-ml-evidence-map/releases/tag/v2026.11.04) contains the two workbooks. The [manifest](release_manifest.json) identifies their source versions and published hashes; the [changelog](CHANGELOG.md) records the repository changes.

All **42 previously reviewed PDFs** are retained with their existing attribution, licenses and checksums. The access index remains a dated companion resource and does not establish complete learning-data availability. See the [PDF directory](public_pdfs/README.md) for the conditions applicable to each third-party article.
