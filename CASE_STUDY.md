# Company summaries for supplier and partner screening

This prototype turns a company record into a short briefing using the Gemini
API. Six prompt versions produced 38 saved summaries across seven synthetic
companies. The latest version uses an overview paragraph and labeled bullets
and captures important winding-up petitions, but still makes factual mistakes. It is a starting
point for source-assisted review, not an automated supplier approval system.

## What a good summary is for this team, and why

The reader needs to decide what deserves closer examination before considering
a company as a supplier or project partner. A useful summary should explain
the business, present important strengths and concerns, and point out missing
information without making the decision for the reader.

I used four quality dimensions:

| Dimension | What it means in this task |
|---|---|
| Factual support | Names, roles, amounts, signs, years, trends and case statuses agree with the record. No invented explanations or outcomes. |
| Material coverage | Retain facts likely to change the reader's next investigation: recorded winding-up status, relevant petitions, losses, negative cash flow/working capital, audit warnings and missing financials. |
| Appropriate interpretation | A pending claim is not a confirmed debt; a claim amount is not a settlement payment; an audit opinion is not a supplier recommendation. |
| Clarity and conciseness | Make important facts easy to scan, avoid repetition and unnecessary field lists, and preserve material context. V6 uses a short opening paragraph plus labeled bullets and a flexible 150-250-word guideline. |

The coverage choices follow the screening purpose. Business activity establishes
context; financial trends describe performance; cash flow and obligations help
identify liquidity questions; legal matters and audit warnings can require
specific follow-up. Liabilities should be considered alongside assets, equity,
cash flow and reporting dates, rather than treating a large number alone as
evidence of distress. Largest ownership and director overlap provide context,
not proof of good or bad governance.

Materiality depends on the record. For example, naming a pending winding-up
petition is more useful than listing several routine case amounts. Conversely,
a company with no financial years needs an explicit information limitation,
not an invented performance assessment. A summary need not repeat every field.

V1 mixed paragraphs and bullets; V2-V5 requested three paragraphs and an upper
target of 200 words (V1 also aimed for 150-200). After reviewing the results,
the candidate preferred a paragraph-plus-bullets format and accepted more than
200 words when justified. V6 implements that preference, using 150-250 words
as a guideline rather than a pass/fail cutoff. Sparse records may need less;
complex records may need more. These are project design choices, not assessment
requirements. Earlier measurements are retained as history, not reclassified
as factual failures. Actual screening users have not validated the format.

Basic terminology was checked using [ICAEW's audit-report explanation](https://www.icaew.com/technical/audit-and-assurance/audit/reporting-and-completion/understanding-audit-reports),
the [Malaysian Judiciary's civil-case guide](https://www.kehakiman.gov.my/en/procedures-civil-cases)
and [IFRS guidance on financial-statement presentation](https://www.ifrs.org/issued-standards/list-of-standards/ias-1-presentation-of-financial-statements.html/).
These support interpreting fields; they do not establish that this particular
summary design is optimal. Feedback from actual screening users remains needed.

## What you built

The implementation is a small Python script, [generate.py](generate.py):

1. Load `GEMINI_API_KEY` from a local, ignored `.env` file.
2. Read records from `data/companies.jsonl` and select company IDs.
3. Send each complete record and the versioned prompt to Gemini through the
   official `google-genai` SDK.
4. Save a summary per company in `summaries/<version>.jsonl`, with
   `registrationNumber` and `summary` fields.
5. Save the exact prompt, requested model and complete API replies in
   `responses/<version>.jsonl` for inspection and reuse.

The model used for the successful saved experiments was
`gemini-3.5-flash-lite`, accessed through Google AI Studio's free tier. The
recorded model version in the responses is also `gemini-3.5-flash-lite`.
Temperature, seed and other sampling settings were not explicitly controlled.

I used direct record-to-summary generation. The records fit in a request and
the required evidence is already supplied, so this implementation does not need
retrieval, a vector database, model training or a new frontend. The supplied
viewer reads the output files and supports comparing versions.

The script saves each completed response, spaces requests 15 seconds apart and
skips companies already saved when rerun. It checks that a response completed
normally and contains text; that check does not establish factual correctness.
It also checks that the model and prompt match before resuming an existing
version. There is no custom automatic retry loop or automated fact checker.

An initial attempt with `gemini-2.5-flash-lite` returned a model-access error;
successful experiments used the replacement above. A temporary 503 high-demand
error motivated resumable runs. These setup failures are not summary-quality
results. API availability and quotas can change.

### Company selection

I used a deliberately varied sample instead of all 50 records:

| Registration number | Reason for selection |
|---|---|
| SYN-000029 | Rising revenue but declining profit; tests mixed financial trends. |
| SYN-000067 | Recurring losses, negative operating cash flow and negative latest working capital. |
| SYN-000286 | Missing intermediate financial year, concentrated ownership and mixed litigation including a pending winding-up petition. |
| SYN-000302 | No financial records; tests handling of absent evidence. |
| SYN-000545 | Recorded winding-up status despite historical profits, an audit warning and multiple case statuses. |
| SYN-000165 | Added in V3: plaintiff in a settled claim, negative working capital, and different registered/operating locations. |
| SYN-000802 | Added in V3: one financial year, a loss and negative operating cash flow. |

The first five were development examples from V1. The last two were first
generated after V3 was frozen, but their results then informed V4 and V5.
Consequently, all seven are now development/regression examples. This sample
does not support population-level accuracy estimates for the other 43 companies.

### AI assistance

OpenAI Codex helped implement and simplify the script, draft prompts, inspect
source records, review generated outputs, and draft this documentation. Gemini
generated the saved summaries. Codex's reviews are AI-assisted assessments,
not independent human judgments. No separate automated LLM scoring service was
implemented. 

## How you know whether it's good

I compared each version with its source records for factual support, material
coverage, appropriate interpretation and readability. The criteria evolved
with observed failures; the initial review was exploratory. Checks for V3-V5
were written down before each respective run in `evaluation/*-plan.md`.

Review notes and specific source evidence are in
[evaluation/](evaluation/). Word counts use `len(summary.split())`; this counts
whitespace-separated tokens, including Markdown tokens in earlier versions.
The earlier 200-word upper target is reported below for historical comparison,
not as an accuracy score or the current acceptance rule. V6 is judged on useful
coverage and readability; its length is reported descriptively.

| Version | Records | At or below 200 words (historical diagnostic) | Observed result |
|---|---:|---:|---|
| V1 | 5 | 3/5 | Mostly supported figures, but a dismissed case appeared inside a Pending section and was repeated elsewhere. |
| V2 | 5 | 3/5 | Fixed that grouping issue but described a claim amount as an employment case's settlement amount. Also dropped useful working-capital information. |
| V3 | 7 | 6/7 | Restored working capital and claim wording, but falsely described increasing profit as falling and merged registered/operating locations. |
| V4 | 7 | 5/7 | Fixed those trend/location problems, but omitted the type of a pending winding-up petition and remained verbose. |
| V5 | 7 | 7/7 | Named the petitions and shortened output, but introduced an incorrect management designation and inconsistent case counts. |
| V6 | 7 | 4/7 | Adopted paragraph-plus-bullets and fixed those V5 errors, but introduced numeric and operating-location errors. The old word cutoff is no longer an acceptance rule. |

This is not evidence that each later version is better overall. One generation
per company/version cannot separate prompt effects from normal model variation,
and brevity can reduce useful coverage. No model comparison, repeated-run
reliability study or overall factual-accuracy percentage was established.

### Three concrete findings

**Missing context matters even when numbers are correct.** V4's SYN-000286
summary included two pending claims and their amounts, but omitted that the
RM355,900 matter was a winding-up petition. V5 identifies it as a pending
petition while retaining the company's recorded Active status. That fixes a
specific material omission without implying a final court outcome.

**Fluent wording can invent a relationship.** V5's SYN-000165 summary calls
Director 5 the managing director. The source lists Director 5 as Director and
Director 1 as Managing Director. The majority shareholding of 98.34% is correct;
the attached management designation is not.

**A correct total can hide an incorrect breakdown.** V5's SYN-000545 summary
states eight cases but lists four pending contract claims and one pending
debt-recovery claim, alongside four other cases. This adds up to nine. The
source has three pending contract claims and one pending debt-recovery claim,
for eight cases overall. V5 fixed petition coverage but regressed on counting.

All six prompt/output versions and full replies are retained. A consistency
check confirmed 38 valid, nonempty summary records, unique company IDs within
each version, matching source IDs and logged prompts, and saved text matching
the full API replies. These checks validate the artifacts, not their meaning.
No generated wording was silently repaired to make results look better.

### V6 presentation change and findings

Following the candidate's feedback, V6 uses an introductory paragraph and labeled
bullets, with a flexible 150-250-word guideline. Its seven summaries span 109-269
words. More than 200 words is not itself a failure: material coverage and
repetition determine whether extra length helps. The candidate's preference
supports this design choice but is not a usability study with screening users.

V6 preserves the important petitions and fixes the V5 management-title and
case-count errors. However, it miscopies Jaya's borrowings as RM14,975,828 rather
than RM14,975,582, and invents a claim aggregate of RM7,975,400 where the source
amounts sum to RM6,823,500. It also infers operating locations from registered
state fields without explicit support. The claim aggregate is unnecessary;
even a correct sum across mixed case statuses would not establish debt owed.
These findings are detailed in [the V6 review](evaluation/v6-review.md).

My conclusion is that V6 is a useful presentation candidate with known errors,
not a reliable unreviewed screening brief. It is submitted with its experiment
history rather than represented as an error-free final solution. Independent
candidate source verification and end-user usefulness validation are still
needed. No supplier decisions were made using these outputs.

## What you'd do next, and how you'd keep improving it

I would stop adding prompt rules as the main strategy and address the remaining
failure modes directly:

1. **Verify the current sample with a human reviewer.** Record missed material
   facts and misleading claims, not just whether the prose sounds plausible.
   Any corrected summaries should be saved as a separately labeled reviewed
   version with the intervention disclosed.
2. **Calculate exact facts in Python.** Derive case totals/status groups and
   financial change directions deterministically; map names to their actual
   designations. Then let the LLM turn verified facts into readable prose.
   This would reduce opportunities for mistakes but would not guarantee every
   generated statement is faithful. It has not been implemented here.
3. **Run a controlled model comparison.** Freeze the prompt and records, try
   another available model, and compare the same dimensions. Repeat some
   generations to assess variability, with responses cached for reuse.
4. **Evaluate different companies.** Define material facts before reading the
   outputs, keep the test set separate from prompt development, and report
   results separately. Include mixed plaintiff/defendant roles and more
   missing-data, audit and financial situations.
5. **Validate the intended use.** Ask screening users whether the summary makes
   the important follow-up questions apparent. Measure serious factual errors
   and missed material facts alongside readability, cost and latency.

For ongoing changes, retain a small regression set containing the observed
failures, preserve raw outputs and prompts, and compare new versions before
accepting them. Changing models should trigger the same checks. Expanding to
all 50 companies is optional; it is less valuable than understanding whether
the approach is accurate and useful on a justified sample.

Run instructions and the limits of reproduction are in [RUNNING.md](RUNNING.md).
Exact wording may differ on regeneration because provider defaults and model
behavior are not fixed by this project.
