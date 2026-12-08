# V1 versus V2 pilot comparison

Reviewed on 8 December 2026 by Codex. This is an AI-assisted source review;
the candidate should independently confirm findings before submitting them.

## Experiment

Model: `gemini-3.5-flash-lite` for both versions. Same five development records.
V1 uses `prompts/v1.txt`; V2 uses `prompts/v2.txt`. Outputs and full responses
are preserved separately in `summaries/` and `responses/`.

V2 changes: three short paragraphs, latest-year financials plus trends,
less routine detail, strict status grouping and no duplicated litigation cases.
The script now selects `prompts/<VERSION>.txt` with the same VERSION used for
output files. No sampling settings were explicitly set or controlled. One
generation per company per version cannot distinguish prompt effects from all
normal model variation. This sample was used to develop V2, not held out.

Checked factual support, coverage, unsupported conclusions, and readability
against `data/companies.jsonl`, following `evaluation/v1-review.md`.
Word counts use `len(summary.split())`, including whitespace-separated Markdown
tokens. The 150-200 target allows shorter summaries when records are sparse.

## Comparison

| Company | V1 words | V2 words | Findings |
|---|---:|---:|---|
| SYN-000029 | 192 | 181 | Revenue growth versus profit decline is now explicit and figures match. Still lists every shareholder and all three years' revenue/profit despite the compression instructions. Omits V1's borrowing information and still omits negative latest free cash flow. Clearer synthesis, but prioritization remains weak. |
| SYN-000067 | 212 | 160 | Latest figures, declining revenue, widening losses and persistent negative operating cash flow are correct. Removes the unnecessary winding-up disclaimer. However, drops the RM4,230,894 negative 2024 net working capital and RM14,975,582 borrowings included in V1. Shorter with a material coverage tradeoff. |
| SYN-000286 | 184 | 229 | Correctly identifies missing 2023, financial trends, the pending winding-up petition and case counts: 2 Pending, 2 Settled, 1 Dismissed, 1 Judgment entered. However, says an employment claim was "settled for approximately RM 231,100." The source only gives claimAmount=231100 and status=Settled, not a settlement amount. This is a misleading amount interpretation and a regression. Also exceeds the word target. |
| SYN-000302 | 107 | 116 | Correctly acknowledges absent financial records and director/shareholder overlap; no invented financial performance. Short output is appropriate. Final sentence adds the awkward phrase "regarding material litigation or information limitations" to the empty-case statement. |
| SYN-000545 | 301 | 254 | Fixes V1's case-grouping problem: 4 Pending, 1 Settled, 1 Dismissed, 1 Withdrawn, 1 Judgment entered; no duplicated dismissed case. Preserves recorded winding-up status and the FY2022 going-concern audit wording. Financial amounts and highlighted pending claims match. Still exceeds 200 words and lists several historical figures. Does not explain the type of the judgment-entered case (a winding-up petition), although its status count is correct. |

The newly included independent director in SYN-000286 is supported by the
source: Director 3 is Independent Director, appointed 2024-12-07. Relative
wording such as "recently appointed" is less useful than a dated statement or
omission. V2's "these do not constitute going-concern warnings" after the
unqualified opinions is unnecessary commentary; just report the supplied audit
wording and year without broad reassurance.

## Outcomes

- All five V2 financial revenue/profit/operating-cash-flow figures match their
  source values or sensible rounding. This does not establish overall accuracy.
- All five follow the requested three-paragraph structure without headings or
  bullets.
- The specific SYN-000545 case-grouping error observed in V1 is corrected.
- Two summaries exceed 200 words in each version: V1 SYN-000067/SYN-000545;
  V2 SYN-000286/SYN-000545. Length compliance did not improve by this measure.
- Both versions appropriately allow a shorter SYN-000302 summary because
  financial information is absent.
- V2 introduces misleading settled-amount wording and drops useful liquidity
  information for SYN-000067. It is not an across-the-board improvement.

Checked the saved JSONL files: five unique company IDs in each version, five
matching full responses for V2, and the V2 response log contains the exact V2
prompt. No additional model was used as an evaluator. Original outputs were
not edited to hide failures.

## Next decision

Do not describe V2 as fully successful or scale it blindly to all 50. Keep this
comparison as evidence that prompting improved one failure mode but did not
eliminate others. A small next revision should:

1. Require explicit "claim amount" wording for every litigation amount,
   including settled, withdrawn and judgment-entered cases. Verify that no
   wording implies a settlement sum or award absent an explicit source field.
2. Require negative latest net working capital and operating cash flow to be
   retained when present; avoid compressing away material financial concerns.
3. Give paragraph word budgets and remove minority-shareholder lists and full
   year-by-year financial transcription. Keep consequential audit/status facts.

These revisions are proposed, not implemented or evaluated. After deciding on
a candidate prompt, evaluate unseen companies, including a plaintiff case and
a one-year-only financial record, before making claims about generalization.
