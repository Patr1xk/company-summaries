# V5 versus V4 review

8 December 2026. Codex AI-assisted review against `data/companies.jsonl`.
Candidate verification is needed; this is not an independent human assessment.
Expectations were recorded in `evaluation/v5-plan.md` before generation.

## Experiment

Same seven development/regression records, same `gemini-3.5-flash-lite` model
and API settings, one output each. Only the prompt version changed. These are
not unseen evaluation records. No raw generated text was manually corrected.

Verified seven unique IDs in `summaries/v5.jsonl`, seven matching full responses
in `responses/v5.jsonl`, and a logged prompt equal to `prompts/v5.txt`. All seven
outputs have three paragraphs. Word counts use `len(summary.split())`.

## Results by company

| Company | V4 words | V5 words | Findings |
|---|---:|---:|---|
| SYN-000029 | 195 | 105 | Correct latest revenue, profit, operating cash flow, positive working capital, largest holding, and audit opinions. Correct revenue increase/profit decline compared with 2022, with sufficient numerical precision. Removes minority holdings and repetitive annual figures. Below the preferred 160-word target, but conveys the principal contrast. |
| SYN-000067 | 141 | 93 | Retains the latest loss, negative operating cash flow and negative working capital, plus borrowings RM14,975,582 and current liabilities RM21,963,709. Latest amounts and largest shareholding match. "Continued losses" is supported. Omits the declining revenue trend included in V4, showing a coverage tradeoff from compression. "Borrowing pressure" is an interpretation supported by the cash-flow/working-capital context, not proof of default; total borrowings and current liabilities should not be treated as interchangeable or added without checking overlap. |
| SYN-000165 | 223 | 147 | Correct registered/operating locations, latest financial figures, negative working capital, plaintiff role, Settled status and RM169,800 claim amount, with settlement amount explicitly absent. However, falsely calls Director 5 the managing director. The source lists Director 5 as Director and Director 1 as Managing Director. Majority ownership does not establish the management designation. Material factual regression from V4. |
| SYN-000286 | 180 | 148 | Fixes V4's primary omission: explicitly names the RM355,900 Pending winding-up petition while retaining recorded Active status. Correct latest financials, lower operating cash flow versus 2022, missing 2023, borrowing/cash context, ownership and case-status counts. Explicitly states settlement amounts are not supplied. Other litigation figures are correct, but not every amount is explicitly called a claim amount; especially "Judgment entered status for RM97,600" could be read as an award. Prefer "judgment-entered debt-recovery case with a claim amount of RM97,600." |
| SYN-000302 | 114 | 54 | Correct profile/ownership, absent financial years and empty case list. Removes unnecessary minority holdings. "The company's role is not specified" is unnecessary when no cases exist; it does not identify a substantive data gap. |
| SYN-000545 | 233 | 164 | Retains winding-up status, latest financials, FY2022 audit warning, later positive working capital, and explicitly identifies both withdrawn and judgment-entered winding-up petitions with claim amounts. But the legal enumeration is wrong: it says four pending breach-of-contract claims plus one pending debt-recovery claim. The source has three pending breach-of-contract claims plus one pending debt-recovery claim. Its listed groups therefore sum to nine although it states eight total. Material count regression from V4. "52.17% overlap" is unclear wording for the largest shareholder's stake. |
| SYN-000802 | 119 | 95 | Correct business/state, director/shareholder identity and 72.94% holding, FY2024 revenue/loss/negative operating cash flow, positive working capital, year-end and unqualified audit opinion. States no other financial years are available and invents no trend. Empty-case statement is appropriately limited to the supplied record. |

## Verified material errors

### SYN-000165: invented designation

Generated: "largest shareholder and managing director, Director 5."

Source `relationships.directors`:
- Director 1: Managing Director.
- Director 5: Director.

Corrected wording could be "Director 5, a director, is the largest shareholder
with 98.34%." This is a proposed correction, not an edit to the saved output.

### SYN-000545: inconsistent case enumeration

Source grouping:
- Three pending breach-of-contract claims.
- One pending debt-recovery claim.
- One dismissed breach-of-contract claim.
- One settled breach-of-contract claim.
- One withdrawn winding-up petition.
- One winding-up petition with judgment entered.

Total: eight. V5 replaces the first count with four, yielding nine in its
enumeration. Correcting that first count to three resolves the inconsistency.
The saved raw output has not been corrected.

The FY2022 audit warning and negative working capital are separately supported
source facts. Wording should not imply the audit opinion itself explains the
working-capital amount, since only the opinion text is supplied.

## Decision

V5 succeeds on the specific materiality targets: it names the winding-up
petitions and eliminates all over-200-word outputs (seven of seven now fit,
versus five of seven in V4). It also removes many routine details. However,
six outputs are below the preferred 160-word target and some useful coverage
is lost; length compliance alone does not establish quality.

V5 is not an overall factual improvement: it introduces an incorrect management
title and inconsistent litigation counts. Do not call it a ready unreviewed
supplier-screening system or claim a numerical overall accuracy rate.
Observations are from one generation per known development company; effects
cannot be attributed solely to the prompt or generalized to all 50 records.

Keep V1-V5 as honest experiment evidence. The candidate should decide whether
to submit this as a prototype with demonstrated limitations or create a
separately labeled, transparently reviewed output version. If correcting text,
disclose AI-assisted editing and subsequent candidate verification. Do not
overwrite raw generations or attribute reviewed accuracy to the pipeline.
