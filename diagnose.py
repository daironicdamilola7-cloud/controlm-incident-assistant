from ast import If
from logging import fatal
import os
from pathlib import Path
from urllib import response
from dotenv import load_dotenv
from mistralai.client import Mistral
from parser import parse_log
from known_errors import KNOWN_ERRORS
import csv 


load_dotenv()
client = Mistral(api_key=os.environ["MISTRAL_API_KEY"])


def diagnose(log_path):
    facts = parse_log(log_path)
    known = KNOWN_ERRORS.get(facts["abend"])
    if known is None and facts["return_code"] is not None:
        known = KNOWN_ERRORS.get("RC")
    if known is None and "JCL" in (facts["status"] or ""):
        known = KNOWN_ERRORS.get("JCL ERROR")
    raw_log = Path(log_path).read_text()

    prompt = f"""You are a z/OS and Control-M operations expert.
    Parsed facts: {facts}
    Verified reference for this abend:
    {known}
    Raw log:
    {raw_log}

In plain English, explain: 1) what failed, 2) the most likely cause, 3) the next action for the operator.
Base your explanation on the verified reference. Don't add causes that aren't supported by it or by the log.
If the verified reference is None, say the abend isn't in the reference table, and judge from the log and return code only. If the job ended normally, say so."""

    response = client.chat.complete( 
    model="mistral-small-latest",
    messages=[{"role": "user", "content": prompt}],
    )

    return {
            "file": log_path.name,
            "job_name": facts["job_name"],
            "abend": facts["abend"],
            "return_code": facts["return_code"],
            "failed_step": facts["failed_step"],
            "diagnosis": response.choices[0].message.content,
        }

if __name__ == "__main__":
    rows = []
    for log_file in sorted(Path("sample_logs").glob("*.txt")):
        print(f"Diagnosing {log_file.name}...")
        row = diagnose(log_file)
        rows.append(row)

    with open("results.csv", "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

    print("Saved results.csv")

