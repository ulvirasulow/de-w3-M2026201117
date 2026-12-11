from pathlib import Path
from sqlalchemy import create_engine, text
ROOT = Path(__file__).resolve().parents[1]
SID = 2026201117
DOMAIN = 'kinoteatr'
def engine():
    return create_engine('duckdb:///' + str(ROOT / 'warehouse.duckdb').replace('\\', '/'))
def sql(name):
    return (ROOT / 'queries' / name).read_text(encoding='utf-8')
