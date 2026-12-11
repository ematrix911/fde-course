# FDE Full Course: Episode 1 starter code

Code for Episode 1 of the Forward Deployed Engineer full course on the MadeInMinutes YouTube channel.
Tested on Windows 11 with Python 3.12.

## Setup
```
pip install --user uv
python -m uv sync
copy .env.example .env      # then put your own free Gemini key (Google AI Studio) in .env
```
Never commit `.env`.

## Run
| What | Command |
|---|---|
| First model call | `python -m uv run first_call.py` |
| Tiny AI service | `python -m uv run uvicorn app:app --port 8011` |
| TypeScript call | `cd ts`, `npm install`, copy `.env` into `ts`, `npx tsx first-call.ts` |
| Challenges | `python -m uv run pytest challenges` |
| Check solutions (PowerShell) | `$env:CHALLENGE_SOLUTIONS=1; python -m uv run pytest challenges` |

Ask the service a question in PowerShell:
```
Invoke-RestMethod -Method Post -Uri http://localhost:8011/ask -ContentType 'application/json' -Body '{"question":"Say hello in five words."}'
```

Model names change often. If you get a `404 NOT_FOUND` for the model, use the one the error message suggests.

`QUIZ.md` has five questions and one interview question.
