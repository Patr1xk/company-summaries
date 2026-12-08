# V4 regression review

8 December 2026. Codex AI-assisted source review, requiring candidate verification.
Checks were recorded in `evaluation/v4-plan.md` before generation. No V4 prompt
or output text was changed after seeing the results.

## Experiment

Seven successful requests to `gemini-3.5-flash-lite`, with the same API settings
and company selection as V3. V4 uses a shorter prompt with neutral trend
instructions, sufficient precision and separate registered/operating locations.
All seven companies are now development/regression records, not unseen tests.
Each version has one generation per company; model variation is not controlled.

Verified seven unique summaries, seven matching full replies, logged prompt
identity, and three paragraphs in every output. Source: `data/companies.jsonl`.

## Company findings

| Company | V3 words | V4 words | Review findings |
|---|---:|---:|---|
| SYN-000029 | 119 | 195 | Fixes coarse profit rounding: RM113,910 in 2022 versus RM96,805 in 2024. Correctly describes revenue increasing, profit decreasing and operating cash flow fluctuating. Other figures, ownership and empty-case wording match. Still lists minority shareholders and many annual values despite instructions to prioritize. |
| SYN-000067 | 136 | 141 | Correct loss RM7,515,861, negative operating cash flow RM5,939,447 and negative working capital RM4,230,894 for 2024. Trend descriptions match; removes V3's copied prompt instruction. Repeats operating cash flow. "Incorporated in Kuala Lumpur" is more specific than the source's state field; prefer "based in Kuala Lumpur." |
| SYN-000165 | 154 | 223 | Keeps activity across Kuching separate from registered state Pulau Pinang, fixing V3's unsupported geographic connection. Revenue, profit and operating cash flow increases match; negative working capital RM63,980 retained. Correct plaintiff role, settled status and RM169,800 claim amount. Does not invent a settlement sum, but omits the explicit statement that it is not provided. Over 200 words and includes routine incorporation/share-capital details. |
| SYN-000286 | 200 | 180 | Fixes the false falling-profit claim: profit rises RM173,231 to RM178,923, while operating cash flow falls RM434,476 to RM220,184 between 2022 and 2024. Missing 2023 acknowledged. Six cases correctly grouped as one Judgment entered, two Settled, two Pending, one Dismissed, with claim amounts distinguished from settlement sums. However, fails to identify that the RM355,900 pending case is a winding-up petition, a material omission for screening. |
| SYN-000302 | 86 | 114 | Correct absence of financials, business/location, Active status and director/shareholder overlap. No invented financial conclusions. Unnecessary minority-shareholding list remains. |
| SYN-000545 | 214 | 233 | Correctly retains winding-up status, latest financials, FY2022 audit warning and eight case-status counts. Explains that negative FY2022 working capital later became positive, fixing the historical emphasis in V3. Highlighted pending/withdrawn claim amounts match the source. Does not identify the type of the judgment-entered case (another winding-up petition). Over 200 words; detailed annual figures displace useful context. |
| SYN-000802 | 90 | 119 | FY2024 year-end 30 June, revenue RM27,799,367, loss RM2,575,829, negative operating cash flow RM1,727,574, positive working capital RM9,480,103 and unqualified opinion match. Explicitly avoids inferring a trend from one year. Ownership/director details match but are longer than necessary. |

## Specific fixes and remaining failures

- Correct trend direction for SYN-000286, with exact small profit amounts.
- No repeated prompt instruction in SYN-000067.
- Registered state and operating area kept separate in SYN-000165.
- Negative latest operating cash flow and net working capital retained for
  the relevant records, without describing old negative working capital as current.
- No litigation amount interpreted as a settlement payment or judgment award
  was identified in this review. Cases are not duplicated under different statuses.
- Five of seven outputs are at or below 200 words; SYN-000165 and SYN-000545
  exceed it. On the original five-company pilot, four of five meet that upper
  bound, the same as V3. Some full-data summaries fall below the preferred
  150-word target; no output is accepted solely on word count.
- Important litigation types can still be omitted even when counts and amounts
  are correct. SYN-000286's pending winding-up petition is the clearest example.
- The instruction to omit minority holdings and routine detail is unreliable.

These are claim-level observations, not a measured overall accuracy rate.
No independent human review or additional LLM evaluator was used. Better
results on examples used to revise the prompt do not demonstrate generalization.

## Recommendation

V4 is a better candidate for source-assisted use than V3 on the observed trend,
precision and geographic failure modes. It remains unsuitable as an unreviewed
screening brief: material coverage and length are still inconsistent.

Keep the raw versions and stop treating more prompt instructions as a guarantee.
Use this experiment history in the case study, including the failures. The
candidate should manually verify the seven briefs and decide whether to
produce a separately labeled reviewed version. If edits are made, disclose
who made them and what was corrected. Do not overwrite model outputs or
attribute corrected accuracy to the automated pipeline.

If time remains, freeze the candidate prompt and evaluate different records,
with material facts specified before reading outputs. The assessment permits
a justified sample; generating all 50 is not necessary for a complete submission.
