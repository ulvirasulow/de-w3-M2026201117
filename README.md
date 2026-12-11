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
