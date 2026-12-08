# V6 review: opening paragraph and labeled bullets

8 December 2026. Codex AI-assisted review against `data/companies.jsonl`;
candidate verification is still needed. Checks were recorded before generation
in `evaluation/v6-plan.md`. Model/API settings and seven development companies
are unchanged from V5. One output each; no unseen or repeated-run test.

## Revised judgment and integrity

The candidate prefers a short overview and labeled bullets, accepting more
than 200 words when justified. V6 uses a flexible 150-250-word guideline.
This changes presentation criteria, not earlier factual findings. Historical
word counts remain unchanged. Evaluate repetition and coverage, not a cutoff.

Verified seven unique IDs, seven matching full replies, the exact logged prompt,
and an opening paragraph followed by Financials, Ownership and Legal matters
bullets in every output. Relevant Information gaps bullets are present.
Some labels are bold and others plain, so styling is not fully consistent.
Raw outputs have not been corrected.

## Company findings

| Company | Words | Source review |
|---|---:|---|
| SYN-000029 | 183 | Financial amounts, actual trends, positive working capital, borrowings, largest holding, director overlap and empty case list match. Lists many annual figures and repeats Active status; those are readability issues rather than factual errors. |
| SYN-000067 | 205 | Correct latest revenue, loss, negative operating cash flow and negative working capital, with declining revenue and widening losses. But misstates FY2024 borrowings as RM14,975,828; source says RM14,975,582. The RM246 difference does not change the broad narrative, but fails exact support. Repeated annual figures/minority holdings add detail. |
| SYN-000165 | 183 | Correct latest financials, actual trends, negative working capital, registered/operating locations, plaintiff role, Settled status and RM169,800 claim amount. Does not repeat V5's invented Managing Director designation. Some routine incorporation/case metadata remains. No settlement sum is invented, although its absence is not explicitly stated. |
| SYN-000286 | 233 | Correct financial figures/trends, ownership/designations, and six-case grouping. Explicitly names the Pending winding-up petition and labels every litigation amount as a claim amount. Acknowledges missing 2023. Also describes absent FY2025 data as missing; it is not supplied, but no overdue filing is established. The operating-area disclaimer adds little. |
| SYN-000302 | 109 | Correct absent financials, business/state/status, holdings/director overlap and empty case list. Financials and Information gaps repeat the same limitation. Minority holdings could be shortened. |
| SYN-000545 | 269 | Correct financial amounts/trends, audit warning/year, later positive working capital, director roles, winding-up status and eight-case status breakdown. Both withdrawn and judgment-entered winding-up petitions are identified. But the generated claim total RM7,975,400 is wrong: supplied claims sum to RM6,823,500. Also infers operations in Selangor from the state field, which does not explicitly provide an operating area. Above the guideline; repeated annual detail is a more useful criticism than length alone. |
| SYN-000802 | 146 | Correct FY2024 revenue/loss/negative operating cash flow, positive working capital, borrowings, ownership and single-year limitation; no invented trend. But says its operating area is also Kuala Lumpur: only its state is supplied. This is an unsupported geographic inference. |

Counts use `len(summary.split())`, including whitespace-separated Markdown labels.
Range: 109-269 words. Four are within 150-250, two shorter, one longer. These
categories are descriptive, not pass/fail scores.

## Verified discrepancies

- SYN-000067 FY2024 `statements.borrowings`: **14,975,582**, not 14,975,828.
- SYN-000545 claim amounts:
  40,100 + 690,500 + 98,000 + 3,840,700 + 606,600 + 10,000 + 1,165,200 +
  372,400 = **6,823,500**, not 7,975,400.

Even a correct claim sum across pending, settled, dismissed and withdrawn cases
would not establish outstanding debt or total financial exposure. The model
introduced this unnecessary aggregate; it was not a required summary field.

## Comparison and decision

V6 implements the requested presentation. As a reviewer judgment, labels make
financial, ownership, legal and missing-data information easier to locate.
Actual screening users have not tested that judgment.

V5's false designation in SYN-000165 is absent. Its inconsistent enumeration in
SYN-000545 is fixed: four Pending, one Dismissed, one Withdrawn, one Judgment
entered and one Settled correctly totals eight. Important petitions are retained.

However, V6 introduces two numeric errors and unsupported operating-location
claims. It is not an unqualified improvement or a verified screening system.
Regression fixes on known data do not demonstrate generalization. No overall
accuracy percentage or independent human verification is claimed.

Use V6 as the current presentation candidate with source checking before use.
Future work should compute derived facts in Python or omit unnecessary
aggregates, constrain geographic assertions to explicit fields, and compare
models under fixed criteria. Any corrected version must be separately labeled
and disclosed; do not overwrite raw V6.
