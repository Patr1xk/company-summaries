# V4 regression checks, written before generation

8 December 2026. Model/API settings unchanged; one output per company.
V4 shortens and neutralizes trend instructions, adds sufficient financial
precision and separates registered state from operating area.

All seven companies are now development/regression examples: SYN-000029,
SYN-000067, SYN-000165, SYN-000286, SYN-000302, SYN-000545, SYN-000802.
The two added in V3 are no longer unseen because their failures informed V4.
Do not report V4 as a held-out test or change its prompt after seeing outputs.

Retain the existing accuracy, coverage, unsupported-claim and readability
dimensions. Check <=200 whitespace-separated words and three paragraphs, but
give factual accuracy and important warnings priority over brevity.

Specific checks:
- SYN-000029: report the actual rise in revenue and decline in profit; use
  enough precision to distinguish RM113,910 from RM96,805.
- SYN-000067: retain negative latest net working capital RM4,230,894, loss
  RM7,515,861 and negative operating cash flow RM5,939,447; no copied instructions.
- SYN-000286: profit rose from RM173,231 to RM178,923; operating cash flow fell.
  Acknowledge absent 2023; preserve case statuses and claim/settlement distinction.
- SYN-000302: no invented financials; largest shareholder is also a director.
- SYN-000545: prominent winding-up status and FY2022 going-concern warning;
  correct case grouping. Do not imply negative FY2022 working capital persists
  into FY2024, when it was positive RM1,574,150.
- SYN-000165: plaintiff, not defendant; settled case has claim amount RM169,800
  and no settlement sum supplied. Do not merge state Pulau Pinang with activity
  across Kuching. Net margin rose from 3.97% in 2022 to 4.25% in 2024, while
  gross margin declined; any margin statement must identify which margin.
- SYN-000802: only FY2024 financials, loss and negative operating cash flow;
  no invented historical trend.

Save original outputs and report limitations rather than silently correcting
them. Further evaluation on different companies would still be necessary for
generalization claims, even if these regression checks pass.
