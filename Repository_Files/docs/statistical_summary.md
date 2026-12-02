# Recomputed statistical summaries

Computed from [evidence.xlsx](../evidence.xlsx), `Evidence table`, with [scripts/reproduce.py](../scripts/reproduce.py). These are study-level frequencies under the [coding guide](coding_guide.md). Source-specific qualifications remain in the evidence table.

## Denominators

- Full corpus, assigned tiers and validation/UQ/availability attributes: **121 studies**. NR and NA remain in the denominator.
- Model/analysis families: **120 studies**, excluding EML-022 (`No standalone predictor`). Exploratory analyses remain eligible for their documented families.
- Model families and validation/UQ attributes can overlap; assigned tiers are mutually exclusive summary categories.

## Model-family frequencies

| Family | Studies | % of 120 |
|---|---|---|
| Neural networks | 77 | 64.2% |
| Tree-based models | 48 | 40.0% |
| Kernel methods | 35 | 29.2% |
| Linear/regularized regression | 53 | 44.2% |
| Unsupervised methods | 7 | 5.8% |
| Other | 17 | 14.2% |

There are **237 study-family memberships**. A study is counted at most once per family.

## Assigned tiers

| Assigned tier | Studies | % of 121 |
|---|---|---|
| Tier 6 | 8 | 6.6% |
| Tier 5 | 20 | 16.5% |
| Tier 4B | 7 | 5.8% |
| Tier 4A | 2 | 1.7% |
| Tier 3B | 1 | 0.8% |
| Tier 3A | 7 | 5.8% |
| Tier 2 | 0 | 0.0% |
| Tier 1 | 65 | 53.7% |
| NR | 9 | 7.4% |
| NA | 2 | 1.7% |

NR means insufficient evidence to assign a tier; NA means that predictive validation is inapplicable. The precedence rule serves the summary table and does not turn the categories into a single model-quality score.

## Validation, uncertainty and availability

| Attribute | Yes | No | Not reported | Unclear | NA | Blank | Yes / 121 |
|---|---|---|---|---|---|---|---|
| Qualifying independent evaluation | 35 | 71 | 1 | 12 | 2 | 0 | 28.9% |
| Prospective experimental validation | 28 | 85 | 0 | 6 | 2 | 0 | 23.1% |
| Prospective computational validation | 7 | 111 | 0 | 1 | 2 | 0 | 5.8% |
| Closed-loop experimental design | 8 | 110 | 0 | 1 | 2 | 0 | 6.6% |
| Predictive uncertainty quantified | 20 | 0 | 97 | 2 | 2 | 0 | 16.5% |
| Uncertainty used for decision-making | 14 | 4 | 101 | 0 | 2 | 0 | 11.6% |
| Uncertainty calibration or coverage evaluated | 0 | 0 | 119 | 0 | 2 | 0 | 0.0% |
| Public data | 48 | 40 | 28 | 5 | 0 | 0 | 39.7% |
| Public code | 9 | 3 | 108 | 1 | 0 | 0 | 7.4% |

Thirty-five studies met the criteria for qualifying independent evaluation. Seven studies were assigned to Tier 4B (Independent external validation). Prospective experimental testing (28), prospective computational testing (7) and experimental closed-loop design (8) remain separate attributes. Predictive uncertainty is quantified in 20 studies and informs decisions in 14. Calibration/coverage evaluation is `Not reported` in 119 and `NA` in two; zero positive records does not establish that calibration is impossible or was absent from every inaccessible resource.

## Split-unit memberships

| Withheld unit/status | Studies |
|---|---|
| Chemical family/scaffold | 2 |
| Formulation | 12 |
| Not applicable | 7 |
| Not reported | 27 |
| Record | 75 |
| Source | 1 |

Multiple documented evaluation schemes can contribute multiple split-unit memberships. Sequential acquisition is not a split unit.

## Remaining unresolved evidence

**28 fields in 17 studies** retain `Unclear`; [unresolved_fields.csv](../data/unresolved_fields.csv) reproduces their notes and locators. **Nine** studies retain tier `NR`, and **two** have tier `NA`. No unknown state is converted to a confirmed negative for counting.

NR: EML-003, EML-006, EML-030, EML-043, EML-049, EML-056, EML-062, EML-064, EML-101.

NA: EML-022, EML-048.
