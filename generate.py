"""Generate company summaries with Gemini."""

import json
import os
import time
from pathlib import Path

from google import genai
from google.genai import errors
from dotenv import load_dotenv

MODEL = "gemini-3.5-flash-lite"
VERSION = "v5"
# Set to None to process all 50 companies.
COMPANY_IDS = {
    "SYN-000029", "SYN-000067", "SYN-000302", "SYN-000286", "SYN-000545",  # Pilot
    "SYN-000165", "SYN-000802",  # Regression checks: plaintiff case and one financial year
}
ROOT = Path(__file__).resolve().parent


def main():
    load_dotenv(ROOT / ".env")
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit("Add GEMINI_API_KEY to your .env file.")
    client = genai.Client(api_key=api_key)
    prompt = (ROOT / "prompts" / f"{VERSION}.txt").read_text(encoding="utf-8")
    with (ROOT / "data/companies.jsonl").open(encoding="utf-8") as data:
        companies = [json.loads(line) for line in data if line.strip()]

    summary_path = ROOT / "summaries" / f"{VERSION}.jsonl"
    response_path = ROOT / "responses" / f"{VERSION}.jsonl"
    response_path.parent.mkdir(exist_ok=True)
    settings = {"model": MODEL, "prompt": prompt}
    if response_path.exists():
        with response_path.open(encoding="utf-8") as previous:
            if json.loads(previous.readline()) != settings:
                raise SystemExit("Model or prompt changed. Choose a new VERSION.")
    completed = set()
    if summary_path.exists():
        with summary_path.open(encoding="utf-8") as previous:
            completed = {json.loads(line)["registrationNumber"] for line in previous if line.strip()}

    with summary_path.open("a", encoding="utf-8") as summaries, response_path.open("a", encoding="utf-8") as responses:
        if response_path.stat().st_size == 0:
            responses.write(json.dumps(settings) + "\n")
            responses.flush()
        for company in companies:
            company_id = company["registrationNumber"]
            if COMPANY_IDS is not None and company_id not in COMPANY_IDS:
                continue
            if company_id in completed:
                print(f"Already saved {company_id}; skipping.")
                continue

            try:
                response = client.models.generate_content(
                    model=MODEL,
                    contents=json.dumps(company),
                    config={"system_instruction": prompt},
                )
            except errors.ServerError as error:
                raise SystemExit(
                    f"Gemini server error {error.code}. Progress saved; try running again later."
                ) from None
            responses.write(json.dumps({"registrationNumber": company_id, "response": response.model_dump(mode="json")}) + "\n")
            responses.flush()

            if not response.candidates or response.candidates[0].finish_reason != "STOP" or not response.text:
                raise ValueError(f"No complete summary for {company_id}. Check responses/{response_path.name}.")
            summaries.write(json.dumps({"registrationNumber": company_id, "summary": response.text}) + "\n")
            summaries.flush()
            print(f"Saved {company_id}", flush=True)
            time.sleep(15)  # Space out requests for the free tier.


if __name__ == "__main__":
    main()
