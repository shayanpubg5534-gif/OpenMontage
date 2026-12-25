# Legacy (rig v4) production code: kept, not used

The opening and the first cast sheet were built with the custom rig v4 before the Open Peeps cast was approved
(PRODUCTION_AUDIT.md A1, D1). They are kept here unchanged for the record. `build.py` does not import this folder and
`scripts/preflight.py` only reads `production/*.py`. Using any of it again needs an approved `legacy-exception`
decision in `artifacts/decision_log.json`.
