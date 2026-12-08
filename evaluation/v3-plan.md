# V3 checks, recorded before generation

8 December 2026. Same model and API settings as V2. One output per company.
V3 changes only prompt instructions and adds two selected companies.

Five development records: SYN-000029, SYN-000067, SYN-000286, SYN-000302,
SYN-000545. Two new output checks: SYN-000165 (plaintiff in one settled case)
and SYN-000802 (only FY2024 financials). These were selected by source metadata
before generating their summaries. This is a small targeted check, not a random
or representative held-out benchmark; do not tune V3 after reading its outputs.

Use the existing factual support, material coverage, unsupported claims and
clarity dimensions. Specific regression checks:

- Every summary <=200 whitespace-separated words; shorter is fine for sparse data.
- Three plain paragraphs, with no unnecessary minority-shareholder list.
- Latest revenue, profit after tax and operating cash flow match the source.
- Negative latest net working capital and operating cash flow retained where present.
- No settlement sum or judgment award inferred from claimAmount.
- Case status counts/roles match; no case duplicated under another status.
- Recorded winding-up status and historical audit warnings retained where applicable.
- Missing financial years acknowledged; no trend inferred from one year.

Specific new-case expectations to verify, not include as answers in the prompt:
SYN-000165 is plaintiff, not defendant, in a settled debt-recovery case whose
claimAmount is RM169,800; no settlement amount is supplied. SYN-000802 has only
FY2024 data, so no historical financial trend can be established from the record.

Review against the complete source records after generation. Save failures
unchanged and report pilot versus new-case findings separately.
