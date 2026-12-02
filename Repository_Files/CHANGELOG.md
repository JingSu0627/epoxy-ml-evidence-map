# Changes

## v2026.12.02, 2 December 2026

- Renamed column W from `External validation` to `Qualifying independent evaluation` and updated the coding guide and the EML-012 validation evidence note.
- The study-level codes and counts are unchanged. Column W records 35 positive cases, and Tier 4B (Independent external validation) contains seven studies.
- Regenerated the CSV, JSON and Markdown exports and updated the publication checksums. The evidence JSON uses schema version `3.0` for the renamed key.
- The [November release](https://github.com/JingSu0627/epoxy-ml-evidence-map/releases/tag/v2026.11.04) archives the previous version and the original correction records.

## Documentation update, 4 November 2026

The project description, README and related prose were edited for clarity. Uploaded files, generated data views and the literature-search and selection section are unchanged. The v2026.11.04 tag and release attachments retain the original publication snapshot.

## v2026.11.04, 4 November 2026

- Published the evidence revision dated 3 November, with 121 stable study identifiers and 34 fields.
- Added the correction workbook with 17 revision areas and 411 records across all 121 studies.
- Separated prospective experimental testing from computational testing, recorded experimental feedback cycles, and introduced three uncertainty attributes. Incidence flags can overlap; summary tiers remain mutually exclusive.
- Recalculated model-family, validation, uncertainty and availability frequencies, with their denominators and unresolved statuses.
- Added the coding guide, correction summary, CSV/JSON exports and reproduction checks that run without changing the files.
- Completed the repository-version metadata and updated the evidence-file hash in the correction workbook. Scientific entries and workbook styles were preserved.
- Retained the exact literature-search and selection text and all 42 licensed PDFs.

The [revision summary](revisions/revision_summary.md) explains the changes and their scope. Counts are in the [statistical summaries](docs/statistical_summary.md), and file history is documented in [version provenance](docs/version_and_provenance.md).

## Previous public version, 24 September 2026

Commit [`a089912`](https://github.com/JingSu0627/epoxy-ml-evidence-map/tree/a089912b27b806d7ab3a434bbea909f6a1c57849) contains the earlier evidence table, literature-access index and 42 PDFs whose licenses had been reviewed. This version remains available in Git history for comparison.
