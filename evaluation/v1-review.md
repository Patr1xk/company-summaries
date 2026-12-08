# V1 pilot review

Reviewed on 8 December 2026 by Codex (AI-assisted review, not an independent human review).

## Scope and method

Compared all five summaries in `summaries/v1.jsonl` with their matching records
in `data/companies.jsonl`. Checked profile details, shareholder/director overlap,
reported financial figures and trends, audit wording, and litigation details.
Used `responses/v1.jsonl` to confirm the model was `gemini-3.5-flash-lite` and
the logged prompt matched `prompts/v1.txt`.

This is the first exploratory review of the development sample. The priorities
below are reviewer judgments, not a preregistered benchmark or numerical
accuracy score. The sample was deliberately selected for varied situations and
does not establish performance on the remaining 45 companies.

Review dimensions: factual support, material coverage, unsupported conclusions,
and clarity/conciseness. A misleading case classification requires revision.
The prompt aims for 150-200 words, allowing shorter output for sparse records;
this is our design target, not an assessment requirement. Word counts below use
Python `len(summary.split())`, including Markdown tokens separated by whitespace.

## Results

| Company | Words | Findings | Review decision |
|---|---:|---|---|
| SYN-000029, Unity Global Trading | 192 | Reported financials, ownership, status and empty case-list wording match. Revenue rises while profit declines, but the reader must assemble this contrast across separate year descriptions. Borrowings increase from RM2,024,803 to RM2,112,710; "remained stable" is less precise than "increased modestly." | Usable baseline; improve synthesis. |
| SYN-000067, Jaya Prima Travel | 212 | Revenue, losses, negative operating cash flow, borrowing/cash figures, and negative 2024 net working capital match. Correctly identifies declining revenue and widening losses. Slightly over target; the extra statement that no winding-up status is indicated adds little after stating Active. | Usable baseline; shorten. |
| SYN-000286, Cahaya Seri Catering | 184 | Correct actual activity (frozen-food wholesale), Active status, absent 2023 financials, financial amounts, 98.86% ownership, and all six case roles/statuses/amounts. Distinguishes a pending petition from recorded company status. | Usable baseline; no material factual issue identified. |
| SYN-000302, Global Pacific Perunding | 107 | Correct business, state, ownership/director overlap, absence of financial records and supplied empty case list. Shorter than target is appropriate because the record is sparse. | Usable baseline; no material factual issue identified. |
| SYN-000545, Cahaya Golden Systems | 301 | Correct recorded winding-up status, financial amounts, ownership, and FY2022 going-concern audit wording. However, a dismissed case is included within the Pending section and repeated under Dismissed. Significantly over the length target and overly detailed. | Revise before treating as an acceptable summary. |

"Usable baseline" is a summary-quality judgment for these synthetic records,
not approval of a company as a supplier. It does not mean every possible
screening consideration has been captured.

## Material issue: litigation grouping in SYN-000545

Source record:

- `CASE-2025-5499`: Breach of contract, defendant, **Dismissed**, claim RM98,000.
- Pending cases are exactly `CASE-2025-2133`, `CASE-2025-4000`,
  `CASE-2024-9442`, and `CASE-2023-1293`.
- Overall: four Pending, one Settled, one Dismissed, one Withdrawn, and one
  Judgment entered, for eight distinct cases.

The generated "Pending (4 cases)" section lists the four genuine pending cases
but also inserts "CASE-2025-5499 was dismissed." The number four is correct;
the section contains five distinct case IDs and mixes statuses. The dismissed
case appears again in the next section. The model did not simply change its
explicit status to Pending, but the grouping is confusing and could mislead a
reader scanning the heading.

Suggested corrected treatment, derived from the source (not new model output):

> The company is a defendant in eight listed cases: four pending, one settled,
> one dismissed, one withdrawn and one with judgment entered. Pending matters
> include a debt-recovery claim of RM690,500 and three breach-of-contract claims.
> A RM3,840,700 winding-up petition is recorded as withdrawn; another winding-up
> petition, with a claim amount of RM10,000, has judgment entered. Claim amounts
> are not established debts or settlement amounts.

The FY2022 audit warning is **supported**, not a hallucination: the source says
`Unqualified with material uncertainty on going concern`. Preserve both the
warning and its year in a revision.

## Coverage and readability improvements

- Unity: state explicitly that revenue rose but profit after tax declined over
  FY2022-FY2024. Latest free cash flow is negative RM239,509, which is a candidate
  for inclusion if cash generation is prioritized. This is a reviewer-selected
  addition, not a field the original prompt explicitly required in every case.
- Prefer the latest-year figures plus one meaningful comparison over a full
  year-by-year transcription. Summaries should synthesize the record.
- Omit routine incorporation details, minority-shareholder lists and repeated
  status statements when they displace more consequential information.
- Use one consistent structure across summaries. V1 varies between paragraphs,
  detailed nested bullets and multiple headings.
- Retain the successful missing-data handling and cautious empty-case wording.
  No unsupported approval/rejection recommendation was identified in the pilot.

## Next experiment

Create a separate V2 prompt and keep V1 outputs unchanged. Add these instructions:

1. Use three short paragraphs: business/status/ownership; financials; legal
   matters and information gaps. Aim for 150-200 words, shorter if sparse.
2. Prioritize latest-year values and summarize trends instead of listing all
   years. Explicitly describe mixed directions where important.
3. Group litigation strictly by the recorded status; never list a case twice.
   Verify that counts agree with the source. Describe settled/withdrawn amounts
   as claim amounts, never settlement amounts or outstanding debt.
4. Include historical audit warnings with their year. State recorded winding-up
   status prominently without inferring its cause from an individual case.

Generate V2 on the same five records and repeat these checks, particularly the
SYN-000545 case grouping and output length. Then evaluate unseen companies,
including a plaintiff case and a one-year-only financial record: neither is
covered by this pilot. Any rules added after this review must be described as
V2 refinements rather than retrospectively claimed as V1 benchmark criteria.

No prompt edits, regeneration, API calls or independent human verification were
performed as part of this review. A human review by the candidate is still
needed before using the findings in the case study.
