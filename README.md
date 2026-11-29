# Systems Analyst Shortlisting App
![Tests](https://github.com/gwakaclinton-cell/shortlist-app/actions/workflows/test.yml/badge.svg)
![App screenshot](screenshot.png)

COM 2114 CAT 1, Section B, Question 6.

A small Flask web app that applies a company's shortlisting procedure to systems analyst applicants. You tick three boxes about an applicant and the app shows the outcome.

## The Procedure

- Accredited systems analyst with CASE experience: interview on 20th June
- Accredited systems analyst without CASE experience: interview on 2nd July
- Not accredited, with CASE experience: waiting list
- Not accredited, no CASE, with 4GL experience: application photocopied and sent to a public authority
- All other applicants: rejected

## Decision Tree

```mermaid
flowchart TD
    A{Accredited systems analyst?}
    A -- Yes --> B{CASE experience?}
    B -- Yes --> J1[Interview 20th June]
    B -- No --> J2[Interview 2nd July]
    A -- No --> C{CASE experience?}
    C -- Yes --> W[Waiting list]
    C -- No --> D{4GL experience?}
    D -- Yes --> F[Send application to public authority]
    D -- No --> R[Rejected]
```

## Decision Table

| Accredited | CASE | 4GL | Outcome |
|---|---|---|---|
| Yes | Yes | Any | Interview 20th June |
| Yes | No | Any | Interview 2nd July |
| No | Yes | Any | Waiting list |
| No | No | Yes | Sent to public authority |
| No | No | No | Rejected |

## Run It

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Run the Tests

```bash
python -m pytest
```

## Project Structure

- `logic.py`: the decision function
- `app.py`: Flask server and API route
- `templates/index.html`: the web page
- `tests/test_logic.py`: unit tests

Author: Clinton Gwaka