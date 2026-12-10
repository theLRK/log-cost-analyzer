# Log & Cost Analyzer

Analyzes an application log file (`app.log`) and a cloud billing CSV (`billing.csv`) to summarize service `ERROR`/`WARNING` counts, identify over-budget teams, count malformed log entries, and export `report.json` and `report.csv`.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## How to Run

```powershell
python main.py app.log billing.csv
```
