# Week 3 — Cinema Data Warehouse
Python, SQLAlchemy, DuckDB, Star Schema, SCD Type 2 and analytical SQL.

## Run (Windows Git Bash, Python 3.12 recommended)
```bash
python -m venv .venv
source .venv/Scripts/activate
python -m pip install -r requirements.txt
mkdir -p data results screenshots
(cd data && python ../gen_w3.py 2026201117)
python src/load.py
python src/analytics.py
python src/index_benchmark.py
python src/injection_demo.py
python src/report.py
```
`load.py` rebuilds only the project's local warehouse tables. `results/` contains query outputs; raw data and database are ignored by Git. The injection demo uses only a disposable in-memory database.

## Submission
Draw the star schema on paper using `schema.mmd` as reference, write name, ID and date by hand, and save the photo in `screenshots/`. Include ID, whoami and date in terminal screenshots. Make genuine commits while reviewing and implementing DDL, loading, SCD and each query group (at least six). Run all scripts locally before submission. Do not submit unverified timings.
