#!/usr/bin/env python3
"""Recompute the public evidence exports and verify the publication package.

By default this command is read-only. --write regenerates derived CSV, JSON and
Markdown files; it never saves or recodes either Excel workbook.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import sys

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
CORRECTIONS = 'revisions/Evidence_Table_Corrections_for_Reviewers_2026-11-03.xlsx'
FAMILIES = ['Neural networks', 'Tree-based models', 'Kernel methods',
            'Linear/regularized regression', 'Unsupervised methods', 'Other']
TIERS = ['Tier 6', 'Tier 5', 'Tier 4B', 'Tier 4A', 'Tier 3B', 'Tier 3A',
         'Tier 2', 'Tier 1', 'NR', 'NA']
STATUSES = ['Yes', 'No', 'Not reported', 'Unclear', 'NA']
FLAGS = ['Qualifying independent evaluation', 'Prospective experimental validation',
         'Prospective computational validation', 'Closed-loop experimental design',
         'Predictive uncertainty quantified', 'Uncertainty used for decision-making',
         'Uncertainty calibration or coverage evaluated', 'Public data', 'Public code']
CHANGE_LABELS = {
    'Split unit': 'Split unit', 'Assigned tier': 'Assigned tier for summary',
    'External': FLAGS[0], 'Prospective experimental': FLAGS[1],
    'Prospective computational': FLAGS[2], 'Experimental closed loop': FLAGS[3],
    'Predictive UQ': FLAGS[4], 'Used for decisions': FLAGS[5],
    'Calibration/coverage evaluated': FLAGS[6], 'Public data': FLAGS[7],
    'Public code / model implementation': FLAGS[8],
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def labels(value):
    return {s.strip() for s in str(value or '').split(';') if s.strip()}


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def csv_bytes(headers, rows):
    stream = io.StringIO(newline='')
    writer = csv.writer(stream, lineterminator='\n')
    writer.writerow(headers)
    writer.writerows(rows)
    return stream.getvalue().encode('utf-8')


def md(value):
    return str(value if value is not None else '').replace('|', '\\|').replace('\r\n', '\n').replace('\n', '<br>')


def table(headers, rows):
    return '\n'.join(['| ' + ' | '.join(map(md, headers)) + ' |',
                      '|' + '|'.join(['---'] * len(headers)) + '|'] +
                     ['| ' + ' | '.join(map(md, row)) + ' |' for row in rows])


def load_tables():
    wb = load_workbook(ROOT / 'evidence.xlsx', read_only=True, data_only=False)
    try:
        raw = list(wb['Evidence table'].values)
        guide = list(wb['Coding guide'].values)
        for sheet in wb:
            require(not any(c.data_type == 'e' for row in sheet for c in row),
                    f'Excel error cell in {sheet.title}')
    finally:
        wb.close()
    headers = list(raw[0])
    rows = [list(r) for r in raw[1:] if any(v is not None for v in r)]
    studies = [dict(zip(headers, row)) for row in rows]
    require(len(headers) == 34 and len(set(headers)) == 34, 'Expected 34 unique evidence fields')
    require(len(studies) == 121, 'Expected 121 included studies')
    ids = [s['Study ID'] for s in studies]
    require(len(set(ids)) == len(ids), 'Duplicate study identifiers')
    require(set(ids) == {f'EML-{i:03d}' for i in range(1, 122)}, 'Unexpected study identifier set')
    require([r[0] for r in guide[3:37]] == headers, 'Coding-guide field order differs from evidence headers')
    for s in studies:
        require(all(s.get(f) in STATUSES for f in FLAGS), f"Invalid or blank controlled flag: {s['Study ID']}")
        require(s['Assigned tier for summary'] in TIERS, f"Invalid tier: {s['Study ID']}")
        require(labels(s['Controlled model family']) <= set(FAMILIES + ['No standalone predictor']),
                f"Invalid model family: {s['Study ID']}")
        require(bool(labels(s['Controlled model family'])), f"Blank model family: {s['Study ID']}")
        require(bool(s['Validation evidence location']) and bool(s['UQ evidence location']) and
                bool(s['Coding notes and adjudication']), f"Missing evidence locator/notes: {s['Study ID']}")
        if s[FLAGS[3]] == 'Yes':
            require(s[FLAGS[1]] == 'Yes' and s['Assigned tier for summary'] == 'Tier 6',
                    f"Closed-loop/experimental/tier mismatch: {s['Study ID']}")
        if s['Assigned tier for summary'] == 'Tier 6':
            require(s[FLAGS[3]] == 'Yes', f"Tier 6 lacks experimental closed-loop flag: {s['Study ID']}")
        if s[FLAGS[5]] == 'Yes' or s[FLAGS[6]] == 'Yes':
            require(s[FLAGS[4]] == 'Yes', f"UQ attribute lacks quantified predictive UQ: {s['Study ID']}")
    origins = Counter(s['Record origin'] for s in studies)
    require(dict(origins) == {'Database-identified': 118, 'Reviewer-recommended addition': 3},
            'Record-origin counts differ from 118 + 3')
    require({s['Study ID'] for s in studies if s['Record origin'] == 'Reviewer-recommended addition'} ==
            {'EML-119', 'EML-120', 'EML-121'}, 'Reviewer-addition identifiers differ')

    cw = load_workbook(ROOT / CORRECTIONS, read_only=True, data_only=False)
    try:
        revision = list(cw['Revision summary'].values)
        changes_sheet = list(cw['Study-level changes'].values)
    finally:
        cw.close()
    changes = [list(r) for r in changes_sheet[10:] if r[0]]
    require(len(changes) == 411 and {r[0] for r in changes} == set(ids),
            'Expected 411 correction records covering all 121 studies')
    require(revision[34][1] == sha256(ROOT / 'evidence.xlsx'), 'Correction workbook evidence SHA-256 is stale')
    require(revision[4][1] == 'evidence.xlsx', 'Correction workbook revised-file identity is stale')
    by_id = {s['Study ID']: s for s in studies}
    checked = 0
    for row in changes:
        s = by_id[row[0]]
        if row[1] == 'Model-family classification':
            require(labels(row[3]) == labels(s['Controlled model family']), f'Correction family mismatch: {row[0]}')
            checked += 1
        for line in row[3].splitlines():
            label, sep, value = line.partition(': ')
            if sep and label in CHANGE_LABELS:
                require(value == s[CHANGE_LABELS[label]], f'Correction controlled-value mismatch: {row[0]}, {label}')
                checked += 1
    return headers, rows, studies, guide, revision, list(changes_sheet[9]), changes, checked


def build_outputs():
    headers, rows, studies, guide, revision, change_headers, changes, checked = load_tables()
    model_studies = [s for s in studies if 'No standalone predictor' not in labels(s['Controlled model family'])]
    family_counts = Counter(f for s in model_studies for f in labels(s['Controlled model family']))
    tier_counts = Counter(s['Assigned tier for summary'] for s in studies)
    flag_counts = {f: Counter(s[f] for s in studies) for f in FLAGS}
    unresolved = [(s, f) for s in studies for f in FLAGS if s[f] == 'Unclear']
    require(len(model_studies) == 120, 'Expected model/analysis denominator 120')
    require(len(unresolved) == 28 and len({s['Study ID'] for s, f in unresolved}) == 17,
            'Unclear field/study counts differ from the supplied revision')
    expected_guide = [(f, family_counts[f], 120) for f in FAMILIES]
    expected_guide += [(t, tier_counts[t], 121) for t in TIERS]
    expected_guide += [(f, flag_counts[f]['Yes'], 121) for f in FLAGS[:7]]
    for row, (label, count, denom) in zip(guide[59:82], expected_guide):
        require(row[0] == label and row[1] == count and abs(row[2] - count / denom) < 1e-12,
                f'Coding-guide summary mismatch: {label}')
    summary = {
        'evidence_sha256': sha256(ROOT / 'evidence.xlsx'),
        'full_corpus': len(studies), 'model_analysis_denominator': len(model_studies),
        'model_family_counts': {f: family_counts[f] for f in FAMILIES},
        'model_family_memberships': sum(family_counts.values()),
        'assigned_tier_denominator': len(studies), 'assigned_tier_counts': {t: tier_counts[t] for t in TIERS},
        'incidence_denominator': len(studies),
        'attribute_counts': {f: {k: flag_counts[f][k] for k in STATUSES + ['Blank']} for f in FLAGS},
        'record_origins': dict(Counter(s['Record origin'] for s in studies)),
        'split_unit_memberships': dict(sorted(Counter(u for s in studies for u in labels(s['Split unit'])).items())),
        'unclear_fields': len(unresolved), 'unclear_studies': sorted({s['Study ID'] for s, f in unresolved}),
        'nr_tier_studies': [s['Study ID'] for s in studies if s['Assigned tier for summary'] == 'NR'],
        'na_tier_studies': [s['Study ID'] for s in studies if s['Assigned tier for summary'] == 'NA'],
        'correction_records': len(changes), 'correction_studies': len({r[0] for r in changes}),
        'revision_summary_categories': len(revision[10:27]), 'correction_controlled_values_checked': checked,
    }
    outputs = {
        'data/evidence.csv': csv_bytes(headers, rows),
        'data/evidence.json': json_bytes({'schema_version': '3.0', 'source': 'evidence.xlsx',
                                        'source_sha256': summary['evidence_sha256'], 'records': studies}),
        'data/summary_counts.json': json_bytes(summary),
        'revisions/study_level_changes.csv': csv_bytes(change_headers, changes),
        'data/unresolved_fields.csv': csv_bytes(
            ['Study ID', 'Field', 'Status', 'Coding notes and adjudication', 'Validation evidence location', 'UQ evidence location'],
            [[s['Study ID'], f, 'Unclear', s['Coding notes and adjudication'],
              s['Validation evidence location'], s['UQ evidence location']] for s, f in unresolved]),
    }
    guide_md = '# Coding guide\n\nGenerated from the `Coding guide` worksheet in [evidence.xlsx](../evidence.xlsx). '
    guide_md += 'The workbook contains the source definitions and numeric summaries; [statistical summaries](statistical_summary.md) reproduce the counts.\n\n'
    guide_md += '## Evidence-table fields\n\n' + table(guide[2], guide[3:37]) + '\n\n'
    guide_md += '## Assigned-tier definitions\n\n' + table(guide[37], guide[38:47]) + '\n\n'
    guide_md += '## Evidence status, extraction and aggregation\n\n' + table(guide[47], guide[48:58]) + '\n'
    outputs['docs/coding_guide.md'] = guide_md.encode('utf-8')

    stats = '# Recomputed statistical summaries\n\n'
    stats += 'Computed from [evidence.xlsx](../evidence.xlsx), `Evidence table`, with [scripts/reproduce.py](../scripts/reproduce.py). '
    stats += 'These are study-level frequencies under the [coding guide](coding_guide.md). Source-specific qualifications remain in the evidence table.\n\n'
    stats += '## Denominators\n\n'
    stats += '- Full corpus, assigned tiers and validation/UQ/availability attributes: **121 studies**. NR and NA remain in the denominator.\n'
    stats += '- Model/analysis families: **120 studies**, excluding EML-022 (`No standalone predictor`). Exploratory analyses remain eligible for their documented families.\n'
    stats += '- Model families and validation/UQ attributes can overlap; assigned tiers are mutually exclusive summary categories.\n\n'
    stats += '## Model-family frequencies\n\n' + table(['Family', 'Studies', '% of 120'],
        [[f, family_counts[f], f'{100*family_counts[f]/120:.1f}%'] for f in FAMILIES]) + '\n\n'
    stats += f"There are **{sum(family_counts.values())} study-family memberships**. A study is counted at most once per family.\n\n"
    stats += '## Assigned tiers\n\n' + table(['Assigned tier', 'Studies', '% of 121'],
        [[t, tier_counts[t], f'{100*tier_counts[t]/121:.1f}%'] for t in TIERS]) + '\n\n'
    stats += 'NR means insufficient evidence to assign a tier; NA means that predictive validation is inapplicable. '
    stats += 'The precedence rule serves the summary table and does not turn the categories into a single model-quality score.\n\n'
    stats += '## Validation, uncertainty and availability\n\n' + table(['Attribute'] + STATUSES + ['Blank', 'Yes / 121'],
        [[f] + [flag_counts[f][k] for k in STATUSES] + [0, f'{100*flag_counts[f]["Yes"]/121:.1f}%'] for f in FLAGS]) + '\n\n'
    stats += 'Thirty-five studies met the criteria for qualifying independent evaluation. Seven studies were assigned to Tier 4B (Independent external validation). '
    stats += 'Prospective experimental testing (28), prospective computational testing (7) and experimental closed-loop design (8) remain separate attributes. '
    stats += 'Predictive uncertainty is quantified in 20 studies and informs decisions in 14. Calibration/coverage evaluation is `Not reported` in 119 and `NA` in two; '
    stats += 'zero positive records does not establish that calibration is impossible or was absent from every inaccessible resource.\n\n'
    stats += '## Split-unit memberships\n\n' + table(['Withheld unit/status', 'Studies'], summary['split_unit_memberships'].items()) + '\n\n'
    stats += 'Multiple documented evaluation schemes can contribute multiple split-unit memberships. Sequential acquisition is not a split unit.\n\n'
    stats += '## Remaining unresolved evidence\n\n'
    stats += '**28 fields in 17 studies** retain `Unclear`; [unresolved_fields.csv](../data/unresolved_fields.csv) reproduces their notes and locators. '
    stats += '**Nine** studies retain tier `NR`, and **two** have tier `NA`. No unknown state is converted to a confirmed negative for counting.\n\n'
    stats += 'NR: ' + ', '.join(summary['nr_tier_studies']) + '.\n\nNA: ' + ', '.join(summary['na_tier_studies']) + '.\n'
    outputs['docs/statistical_summary.md'] = stats.encode('utf-8')

    rev = '# Evidence-table revision summary\n\n'
    rev += 'Generated from the `Revision summary` worksheet of the [correction workbook](Evidence_Table_Corrections_for_Reviewers_2026-11-03.xlsx). '
    rev += 'Its **17 revision areas** summarize **411 issue records covering 121 studies** in [study_level_changes.csv](study_level_changes.csv). '
    rev += 'Issue records include field separation, reporting-status clarification, editorial changes and scientific recoding; 411 is not a count of independent scientific errors.\n\n'
    rev += 'The November records retain the original field label `External validation`. '
    rev += 'The field is named `Qualifying independent evaluation` in the updated evidence table. All study-level codes are unchanged.\n\n'
    rev += table(revision[9], revision[10:27]) + '\n\n## Comparison scope\n\n'
    rev += '\n\n'.join(str(r[0]) for r in revision[29:32] if r[0])
    rev += '\n\nFor the relationship between the comparison baseline and the previous public workbook, see [version and provenance](../docs/version_and_provenance.md).\n'
    outputs['revisions/revision_summary.md'] = rev.encode('utf-8')
    return outputs, summary


def verify_manifest(summary):
    manifest = json.loads((ROOT / 'release_manifest.json').read_text(encoding='utf-8'))
    for relative, expected in manifest['files'].items():
        candidate = ROOT / relative
        require(candidate.is_file() and sha256(candidate) == expected, f'Publication file hash mismatch: {relative}')
    raw = (ROOT / 'README.md').read_bytes()
    match = re.search(rb'(?ms)^## Literature search and selection status\r?\n.*?(?=^## |\Z)', raw)
    require(match is not None, 'Protected search section missing')
    require(hashlib.sha256(match.group()).hexdigest() == manifest['protected_search_section']['sha256'],
            'Protected search and selection section changed')
    require(summary['evidence_sha256'] == manifest['files']['evidence.xlsx'], 'Manifest evidence mismatch')
    require(manifest['publication']['tag'] == 'v2026.12.02', 'Unexpected publication tag')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate derived CSV/JSON/Markdown; never edit XLSX')
    args = parser.parse_args()
    outputs, summary = build_outputs()
    if args.write:
        for relative, data in outputs.items():
            target = ROOT / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        print(f'Generated {len(outputs)} derived files; both Excel workbooks left unchanged.')
    else:
        for relative, expected in outputs.items():
            require((ROOT / relative).read_bytes() == expected, f'Derived output is stale: {relative}')
        verify_manifest(summary)
        print(f"PASS: workbook/guide counts, {summary['correction_controlled_values_checked']:,} correction comparisons, exports, publication hashes and protected search section.")
    print(f"121 studies; 120 model/analysis studies; {summary['model_family_memberships']} family memberships; 411 correction records.")
    print('Unresolved: 28 Unclear fields in 17 studies; 9 NR and 2 NA tier assignments.')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, FileNotFoundError) as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        sys.exit(1)
