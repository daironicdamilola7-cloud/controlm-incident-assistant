
# Control-M Incident Assistant

An AI assistant that reads z/OS batch job logs and tells operators what failed, why, and what to do next, built with Python, Mistral and Streamlit.

**Live demo:** https://controlm-incident-assistant.streamlit.app

![Screenshot](ctm-incident-screenshot.png)

## The problem
In a z/OS environment, when a batch job fails, it is often hard for a new operator to find the root cause. The answer is spread across several output sections in SDSF (JESMSGLG, JESYSMSG, SYSOUT), and it is easy to get lost before finding the message that matters.

What do you do when a senior colleague isn't available, or when you can't keep up with one? Control-M Incident Assistant gives a first-pass diagnosis: what failed, the most likely cause, and the operator's next step, grounded in verified facts rather than guesses. It doesn't replace an experienced engineer, but it helps you know where to look and what to ask.

## How it works
1. Parser: extracts job, step, abend and return code from the log
2. Known-error table: verified facts for each abend
3. Mistral: writes a grounded diagnosis (what failed, cause, next action)
4. Streamlit: upload a log or try a sample

## What it covers
Diagnoses these incident types: S0C7, S0C4, S806, S013, S913, S878, SB37/SD37, S322, S222, U4038, JCL errors, return codes.

## Design decisions
- Grounded answers: each diagnosis is based on a verified known-error table, not the model's own guesses. When the model told operators to "grant" RACF access themselves (they can't), I fixed it by tightening the reference data, and the next answer was correct.

- Safeguards: upload size limit, a separate budget-capped API key for the public demo, and fictional sample data only.

## Run it locally
```bash
git clone https://github.com/daironicdamilola7-cloud/controlm-incident-assistant
cd controlm-incident-assistant
uv sync
# create a .env file containing: MISTRAL_API_KEY=your-key
uv run streamlit run app.py
```

## What I'd add next
- Scheduler-level incidents (Wait Condition, agent down, file watcher timeouts)

- Structured JSON output, so diagnoses can feed a ticketing tool
