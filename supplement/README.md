# Cross-domain IoT authentication: reproducibility files

See **Supplement_A.pdf** for the screening agreement sample, decision matrix and calculations (English p. 1; Chinese p. 2). The source is Supplement_A.tex.

Run `python -X utf8 check.py` with Python 3.10 or later, assertions enabled. No third-party packages are needed.

- Search.md: database queries and search date. Web of Science and Scopus were limited to English; supplementary sources were considered separately.
- Selection.csv: 202 screening records. The Round field identifies the source grouping for reproducibility, not separate analytical samples.
- NonInclusions.csv: titles, available identifiers and English summaries of decisions for the 60 excluded records, 15 background records and two linked records. The register's scope-level reason is retained where a more specific rationale is unavailable. S69 links a conference item to the journal study; identical content is not assumed.
- ScreeningAgreement.csv: frequencies of paired decisions before consensus. See Supplement A for the denominator and coding rules.
- CodingAgreement.csv: joint frequencies of paired mechanism and evidence codes for the 100 studies initially included in both assessments. Method1 and Method2 denote the two mechanism assignments, not verification tools. Counts are aggregated without identifiers. These frequencies describe the paired coding sample only.
- StudyMap.csv: final assignments and manuscript reference numbers for all 125 studies. S9 has no confirmed DOI. The ten property codes, in table order, are AN, Replay, Rev, MA, SK, MITM, Imp, UL, PFS and KCI. KCI preserves the original terminology. Empty property lists indicate no coded claim among the ten. A study has a single evidence category; study-level co-occurrence does not certify a particular property.
- SourcePointers.csv: citation year and source locations for the included studies. Locations are starting points, not a per-claim verification log. Where proceedings years and citation years differ, the latter are used for descriptive groupings. The eligibility date is the first peer-reviewed online publication, not the citation year.
- origin_export.json: aggregate counts for Figures 4–6, ledger roles, security claims, the joint distribution and the study index. The tables are calculated from StudyMap.csv. ByYear uses citation years; ByRound checks the source groups. The script verifies these data and reproduces the timing projections; it does not rerun the models or device experiments.

The execution records (S3), modeling notes (S5) and case-selection record (S9) belong to the protocol archive identified in the paper. These archive identifiers are distinct from screening identifiers. Use StudyMap.csv for the study classifications and reference numbers.
