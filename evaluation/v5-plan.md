# V5 checks, recorded before generation

8 December 2026. Same seven development/regression companies and model/API
settings as V4. One generation each; no new held-out data. V5 strengthens
materiality and explicitly requires the type and status of winding-up petitions.
The generation code changes only VERSION; no postprocessing or output repair.

Check factual support, material coverage, unsupported claims and readability
against source records. Preserve generated failures unchanged.

Primary V4 issues to test:
- SYN-000286: explicitly identify the pending winding-up petition, not just
  its RM355,900 claim amount or the total number of pending cases.
- SYN-000545: identify the withdrawn and judgment-entered winding-up petitions
  as distinct matters, alongside the recorded company status and FY2022 audit warning.
- Stay <=200 whitespace-separated words, especially SYN-000165 and SYN-000545.
- Omit minority-shareholder lists, incorporation dates, share capital, routine
  case metadata and exhaustive annual financial figures.

Other regression checks retained from V4:
- Correct latest revenue/profit/operating cash flow, meaningful precision and
  actual trend directions, particularly profit increasing in SYN-000286 and
  declining in SYN-000029.
- Negative latest working capital retained for SYN-000067 and SYN-000165;
  negative operating cash flow retained for SYN-000067 and SYN-000802.
- Liability concerns have financial context, not an arbitrary large-number flag.
- Correct case roles/status counts and claim-versus-settlement wording.
- Missing 2023 acknowledged for SYN-000286; no financials invented for
  SYN-000302 or trend invented from a single year for SYN-000802.
- Registered state and operating area kept separate for SYN-000165.

If V5 succeeds, report the specific fixes on these examples rather than claiming
unseen performance or full supplier-screening reliability. Human assessment of
usefulness and broader source verification remain separate work.
