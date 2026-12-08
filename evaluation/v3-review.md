# V3 pilot and new-case review

8 December 2026. Codex AI-assisted review against the supplied source JSON;
candidate verification is still needed. This is not an independent human or
blinded evaluation. Expectations were recorded before generation in
`evaluation/v3-plan.md`. V3 was not edited after its outputs were inspected.

## Experiment and integrity

Seven successful requests to `gemini-3.5-flash-lite`: the five pilot companies
plus SYN-000165 and SYN-000802. Same API call and default model settings as V2;
only the prompt and selection changed. One generation per record. The prompt's
settlement-wording example uses a previously reviewed pilot claim; the new
companies' expected answers were not inserted into the prompt.

Verified seven unique company IDs in `summaries/v3.jsonl`, seven corresponding
full replies in `responses/v3.jsonl`, and a logged prompt identical to
`prompts/v3.txt`. Original generated text is retained, including errors.
V1 and V2 files were not regenerated. Review uses `data/companies.jsonl`.

## Five-company development comparison

| Company | V1 words | V2 words | V3 words | Source review of V3 |
|---|---:|---:|---:|---|
| SYN-000029 | 192 | 181 | 119 | Correctly describes revenue growth and profit decline, and retains major ownership/status. However, rounding both 2022 profit RM113,910 and 2024 profit RM96,805 to approximately RM0.1 million hides the size of the decline. Use thousands for small amounts. No negative latest working capital or operating cash flow to retain. |
| SYN-000067 | 212 | 160 | 136 | Restores negative 2024 working capital (approximately RM4.2 million) alongside negative operating cash flow (approximately RM5.9 million) and loss (approximately RM7.5 million); figures and revenue decline are supported. However, copies the prompt-like phrase "explicitly contrasting revenue growth with falling profit where applicable" into the briefing even though this company has falling revenue. This is confusing output and should be removed, not treated as analysis. |
| SYN-000286 | 184 | 229 | 200 | Fixes V2's settlement-amount implication by labeling all selected amounts as claim amounts. Case role/counts/statuses, pending winding-up petition and missing 2023 are correct. But now falsely says "revenue growth alongside falling profit": profit after tax rose from RM173,231 in 2022 to RM178,923 in 2024. Both round to RM0.2 million in the output, hiding the contradiction. This is a material factual failure. |
| SYN-000302 | 107 | 116 | 86 | Correctly reports absent financial records, Active status, business/location, majority ownership and empty supplied case list. Shorter output is reasonable for the sparse financial record. |
| SYN-000545 | 301 | 254 | 214 | Correct recorded winding-up status, FY2022 going-concern warning, latest financial figures and all eight case-status counts. Amounts explicitly remain claim amounts. Still over 200 words. Repeats negative 2022 working capital and omits that it was positive RM1,574,150 by 2024, creating an unbalanced historical emphasis. The profit-comparison wording is awkward. |

Word counts use `len(summary.split())`, as in previous reviews. V3 has four of
five pilot summaries at or below 200 words, versus three of five for V1/V2.
However, Unity and Jaya are below the preferred 150-word lower bound despite
having full financial records. Shortness alone is not success; material coverage
and readability matter more than meeting a lower word count.

### Important verified regression

SYN-000286's source values are:

- FY2022 profit after tax: RM173,231.
- FY2024 profit after tax: RM178,923.

The direction is upward. V3's falling-profit statement is wrong. V1 and V2
correctly described this increase. A prompt telling the model to contrast
revenue growth and falling profit "where applicable" did not reliably prevent
it from forcing that pattern onto the wrong company. That is a plausible failure
mechanism, not proof of the model's internal reasoning.

## Two companies not previously used for prompt-output development

These were selected by source metadata rather than random sampling. Their
outputs were first generated after freezing V3. Report findings separately
from the five development records; do not infer performance on all 50.

| Company | Words | Findings |
|---|---:|---|
| SYN-000165, Teguh Kirana Freight | 154 | Correct plaintiff role, Settled status, RM169,800 claim amount and explicit absence of a settlement amount. Correct latest revenue/profit/operating cash flow and negative working capital RM63,980. However, says "delivery across Kuching in Pulau Pinang." The record separately gives state=Pulau Pinang and activity=last-mile delivery across Kuching; it does not establish that Kuching is in that state. Keep registered state and operating area separate. "Falling profit margins" is also ambiguous: gross margin fell from 21.84% to 18.68% over 2022-2024, but net margin rose from 3.97% to 4.25% and operating margin rose from 5.97% to 6.34%. Specify which margin and period. |
| SYN-000802, Sinar Gemilang Associates | 90 | Correct business translation, Kuala Lumpur, Active status, 72.94% largest shareholder, FY2024 revenue approximately RM27.8 million, loss approximately RM2.6 million, negative operating cash flow approximately RM1.7 million and positive working capital approximately RM9.5 million. Acknowledges absent other years and invents no historical trend. No cases are listed. The extra statement that winding up is not mentioned adds little. |

Both targeted new-case checks succeeded for their intended dimensions
(plaintiff/claim-amount distinction and no invented one-year trend), but the
plaintiff summary has a separate unsupported geographic connection. Therefore
it would be misleading to call both outputs unqualified passes.

## Decision

V3 improves some known problems: settled amounts are now labeled correctly,
negative latest working capital is retained in the relevant tested records,
and more pilot summaries fit the upper word limit. It is not an acceptable
unreviewed final batch because of the new false profit trend and other issues.
No approval/rejection recommendation was generated.

Do not automatically run all 50 yet. Keep the experiment as evidence of both
progress and regression. A useful next direction is a shorter neutral prompt
that asks for the actual trend direction rather than naming a preferred
contrast. Require enough precision to preserve small financial changes, keep
registered state separate from operating area, and name any ratio being
interpreted. These are proposed refinements, not evaluated improvements.

Given the assessment's time cap, the candidate may instead document the
remaining failure modes and require manual source checks before use. If the
candidate manually edits final summaries, save those as a separately labeled
human-reviewed version and disclose that intervention; do not overwrite the
raw model versions or claim automated accuracy for corrected text.
