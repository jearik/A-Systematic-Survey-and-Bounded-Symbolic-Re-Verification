# Cross-domain authentication in the Internet of Things

Research data for *Security Evidence for Cross-Domain Authentication in the Internet of Things: A Systematic Mapping Study and Symbolic Verification Case Studies*.

## Study data

[StudyMap.csv](supplement/StudyMap.csv) lists the 125 included studies, their manuscript reference numbers, mechanisms, evidence categories, and property codes. [Selection.csv](supplement/Selection.csv) covers 202 screening records: 125 included, 60 excluded, 15 background and 2 linked records. For search strings, reasons for noninclusion, source locations, and agreement denominators, see the [supplement guide](supplement/README.md).

Run `python -X utf8 supplement/check.py` with Python 3.10 or later and assertions enabled. It checks the study counts, agreement coefficients, property and mechanism tables, and timing projections using the study records and aggregate tables. It does not run the protocol models or repeat the measurements.

## Case studies and performance

- [Case-selection record S9](data/S9_PUBLISHED_PROTOCOL_CASE_SELECTION.csv): join paper_id to StudyMap.ID. This file is distinct from the screening identifier S9.
- [Execution records S3](proverif_models/supplement_S3_logs/), [modeling notes S5](proverif_models/supplement_S5_theory_derivations/) and [model sources](proverif_models/) use artifact-specific identifiers. Use StudyMap for manuscript reference numbers and classifications.
- [Performance](performance/) contains desktop measurements and analytical network projections, not field measurements.

[MANIFEST_SHA256.csv](MANIFEST_SHA256.csv) lists file sizes and SHA-256 digests for all payload files except the manifest itself. Data and documentation: [CC BY 4.0](LICENSE-DATA.md); code: [see license](LICENSE-CODE.txt).
