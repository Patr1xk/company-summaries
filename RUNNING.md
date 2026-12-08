# Run and inspect the company summaries

The saved outputs can be reviewed without an API key or another generation run.
Start with CASE_STUDY.md for the approach and findings, and evaluation/v6-review.md
for the latest source review. V6 is a prototype requiring source verification; see its review for findings.

## Setup

From this repository's root folder (ds), use Python 3.14 and uv:

```powershell
uv sync --locked
```

If you do not already have a .env file, copy .env.example to .env and replace the
placeholder with your own Gemini API key. The script loads this file with
python-dotenv and reads GEMINI_API_KEY using os.getenv. Keep .env out of Git.

## View existing summaries

Start the provided viewer without generating any new summaries:

```powershell
uv run uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open http://localhost:8000 and compare V1-V6 beside the source records. The two
companies introduced in V3 have no V1/V2 summaries. Stop the server with Ctrl+C.
The template's Docker alternative is `just up` / `just down` if Docker and just
are installed. See the original README for its setup instructions.

## Generate summaries

```powershell
uv run python generate.py
```

With the project's virtual environment activated, `python -m generate` also works.
This sends records to Gemini and uses the account's API quota. The current model
is gemini-3.5-flash-lite; check availability and your project's quota in AI Studio.

Settings are at the top of generate.py:

- MODEL: Gemini model ID.
- VERSION: selects prompts/<VERSION>.txt and names both output files.
- COMPANY_IDS: seven selected development/regression companies; None selects all 50.

Outputs:

- summaries/<VERSION>.jsonl: one company ID and Markdown summary per line.
- responses/<VERSION>.jsonl: first line records the model and exact prompt;
  subsequent lines contain company IDs and full API responses, including usage metadata.

V1 and V2 contain five companies each; V3-V6 contain seven each. Existing V6
summaries are complete, so running with VERSION="v6" skips all seven API calls.
To resume an interrupted run, keep VERSION, MODEL and prompt unchanged and rerun.
The script appends missing companies and preserves completed summaries.

## Make a new experiment

To rerun the V6 prompt without overwriting the saved evidence:

1. Copy prompts/v6.txt to prompts/v6-rerun.txt.
2. Set VERSION = "v6-rerun" in generate.py.
3. Keep MODEL and COMPANY_IDS unchanged for a comparable run.
4. Run the generation command above and review the new output against the source.

A changed model or prompt requires a new VERSION. The script refuses to resume
when the logged model/prompt differs. Source records and selection are not
snapshotted; keep them unchanged when resuming. There is no automatic recovery
from partially written/corrupted JSONL files.

Requests are spaced 15 seconds apart. This does not guarantee compliance with
every token or daily quota. A 503 server error stops the script with progress
saved; rerun later. There is no custom retry loop beyond SDK behavior. Other
API/network errors can still raise a traceback. Increasing delay will not fix
model-access errors or an exhausted daily allowance.

Completion checks reject absent or incomplete model replies. They do not check
factual accuracy, material coverage or length. Those reviews are in evaluation/.

## Presentation and evaluation

V6 uses a short opening paragraph plus labeled Markdown bullets. Its 150-250-word
guideline is flexible: evaluate important coverage, factual support and repetition
rather than rejecting a summary solely for exceeding a word count. Earlier
versions and their historical length measurements remain unchanged.

## Reproduction limits

The same input, prompt and model may produce different wording on another run.
Sampling settings are not fixed, the provider may update models, and the seven
records are development examples. No independent human evaluation or controlled
model comparison is claimed. Retain raw outputs and label any later corrections
as a separate reviewed version, disclosing AI assistance where applicable.
