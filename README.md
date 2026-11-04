# Epoxy-ML Evidence Map

This repository contains the study-level evidence for the review *Machine Learning for Epoxy Materials: Data Representation, Model Reliability, and Applications*.

The evidence table covers 121 studies in 34 fields. The revision dated 3 November 2026 is available in [release v2026.11.04](https://github.com/JingSu0627/epoxy-ml-evidence-map/releases/tag/v2026.11.04).

## Downloads

| Resource | Contents |
|---|---|
| [Evidence workbook](https://github.com/JingSu0627/epoxy-ml-evidence-map/raw/refs/heads/main/evidence.xlsx) | Current evidence table and coding guide, with one row per study |
| [Correction workbook](https://github.com/JingSu0627/epoxy-ml-evidence-map/raw/refs/heads/main/revisions/Evidence_Table_Corrections_for_Reviewers_2026-11-03.xlsx) | 17 revision areas and 411 detailed records covering 121 studies |
| [Coding guide](docs/coding_guide.md) | Field definitions, validation tiers, evidence statuses and adjudication procedure |
| [Statistical summaries](docs/statistical_summary.md) | Model-family frequencies and validation, uncertainty and availability counts, with their denominators |
| [Revision summary](revisions/revision_summary.md) | Changes to the evidence table, their interpretation and supporting records |
| [Evidence CSV](data/evidence.csv) · [Evidence JSON](data/evidence.json) · [Correction CSV](revisions/study_level_changes.csv) | Values exported directly from the two published workbooks |
| [Full-text access index](docs/full_text_access.md) · [Licensed PDFs (42)](public_pdfs/README.md) | Article access links and licensing information |
| [Version and provenance](docs/version_and_provenance.md) · [Publication manifest](release_manifest.json) | Source files, publication history and SHA-256 checksums |

Cite the [versioned release](https://github.com/JingSu0627/epoxy-ml-evidence-map/releases/tag/v2026.11.04) when referring to the data. The `main` download links above point to the current repository files.

## About the evidence map

The review covers property prediction, state assessment, formulation and process optimization, and simulation acceleration for epoxy materials. The workbook retains all 121 studies. Its fields distinguish evaluation boundaries from the procedures used to generate new evidence, and record experimental feedback and uncertainty assessment separately.

Each study has source locations and notes explaining its coding decisions. The 411 correction entries cover substantive recoding, separated fields, reporting-status clarifications and selected descriptive changes; they should not be interpreted as 411 independent scientific errors. [Version provenance](docs/version_and_provenance.md) explains how the original 27-column comparison table relates to the previous 30-column public workbook.

The search-status section below retains the wording of the preceding public version. The revised evidence table now identifies each study and its record origin. Historical search or screening records remain unavailable where noted; they have not been reconstructed for this publication.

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

## Study identifiers and fields

`Study ID` identifies each record as EML-001–EML-121. `Record origin` distinguishes the 118 database-identified studies from the three reviewer-recommended additions, EML-119, EML-120 and EML-121. Full citations are in the workbook. Use `Study ID` to match records across the evidence table, corrections, access index and PDF manifest. Spreadsheet row numbers apply only to a particular file version.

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

The [coding guide](docs/coding_guide.md) defines all 34 fields and their coding criteria. The [access index](docs/full_text_access.md) and [PDF manifest](public_pdfs/manifest.json) hold the PDF access and licensing information.

## Counts and interpretation

Model-family frequencies use the 120 studies with a model or analysis, excluding EML-022 (`No standalone predictor`). A study can contribute to several families. Tier and attribute frequencies use all 121 studies, including records coded NR, NA or unresolved.

| Model family | Studies | % of 120 |
|---|---:|---:|
| Neural networks | 77 | 64.2% |
| Tree-based models | 48 | 40.0% |
| Kernel methods | 35 | 29.2% |
| Linear/regularized regression | 53 | 44.2% |
| Unsupervised methods | 7 | 5.8% |
| Other | 17 | 14.2% |

The family counts total 237 study-family memberships. Counts for every tier and controlled-field status are in the [complete statistical summary](docs/statistical_summary.md).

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

Validation and uncertainty quantification (UQ) attributes can overlap. Tier assignments follow the stated precedence rule to give mutually exclusive summary categories. The tiers are not quality scores. External validation is positive in 35 studies, while seven studies are assigned to Tier 4B. Separate fields record new computational tests and laboratory measurements of model-selected candidates. Uncertainty computation, its use in decisions and evaluation of its calibration are also recorded separately.

There are 28 Unclear fields across 17 studies, nine NR tier assignments and two NA tier assignments. The guide distinguishes `No`, `Not reported`, `Unclear` and `NA`. Calibration or coverage evaluation is `Not reported` for 119 studies and `NA` for two, so the zero-positive count applies to the reviewed evidence. The [unresolved-field records](data/unresolved_fields.csv) give the notes and source locations for each case.

## Evidence and corrections

The [revision summary](revisions/revision_summary.md) explains changes to the evidence fields. For each entry, the correction workbook and CSV provide the original record, revised record, reason for revision, evidence location and type of change. The validation and UQ revisions include the following cases:

- EML-086, Liu et al. (2024), qualifies for Tier 6 and the experimental closed-loop flag through repeated experimental feedback. Its uncertainty record specifies the scope of the surrogate implementation.
- EML-109, Albuquerque et al. (2024), and EML-110, Rothenhäusler et al. (2024), record predictive uncertainty and its use in acquisition or sampling separately from calibration or coverage evaluation.
- EML-001, Jafari et al. (2026), has positive flags for both external validation and prospective experimental testing.
- EML-115, Shafe et al. (2024), records prospective computational testing separately from laboratory testing of selected candidates.
- EML-087, Jin et al. (2020), identifies the target tested and the purpose of the reported experiments in its validation and experimental-verification descriptions.

The coding guide describes the extraction and adjudication procedure. Repository checks compare the evidence table with the guide, correction records and exports. The study-specific limitations recorded in the table also apply to these summaries. Public code indicates access to an implementation; successful execution and reproduction require separate checks.

## Reproduce the summaries

Use the repository snapshot from release v2026.11.04 for these checks. Its manifest fixes the file hashes, including those of the documentation. Later wording changes on the current branch do not alter that snapshot or its uploaded files.

Python 3.10 or later and `openpyxl` are required. From the downloaded release's repository directory:

```bash
python -m pip install -r requirements.txt
python scripts/reproduce.py
```

The default command reads the files without changing them. It checks study identifiers and origins, coding-guide totals, controlled fields, agreement between the corrections and evidence table, exported files, publication hashes and the unchanged search-status section.

To regenerate the CSV, JSON and Markdown files from the workbooks:

```bash
python scripts/reproduce.py --write
```

Both commands leave the Excel workbooks unchanged. A new evidence revision requires a reviewed manifest and a new version, since the existing checksums refer to the files in the published release.

## Version and access

The version supporting the manuscript is [v2026.11.04](https://github.com/JingSu0627/epoxy-ml-evidence-map/tree/v2026.11.04), published on 4 November 2026. Both workbooks are on the [release page](https://github.com/JingSu0627/epoxy-ml-evidence-map/releases/tag/v2026.11.04). Their source versions and published hashes are listed in the [manifest](release_manifest.json), and repository changes are recorded in the [changelog](CHANGELOG.md).

The collection retains all 42 previously reviewed PDFs with their attribution, licenses and checksums. The access index records article availability at the stated date; access to an article does not establish access to its complete learning data. The [PDF directory](public_pdfs/README.md) lists the conditions for each third-party article.
