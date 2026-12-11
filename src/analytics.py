import csv
from time import perf_counter
from sqlalchemy import text
from common import ROOT, engine, sql
NAMES=['a_monthly.sql','b_top3.sql','c_growth.sql','d_unused.sql','e_scd_compare.sql','scd_versions.sql']
def run(db):
    (ROOT/'results').mkdir(exist_ok=True)
    with db.connect() as conn:
        for name in NAMES:
            start=perf_counter(); result=conn.execute(text(sql(name))); rows=result.fetchall(); elapsed=perf_counter()-start
            with (ROOT/'results'/name.replace('.sql','.csv')).open('w',encoding='utf-8',newline='') as f:
                w=csv.writer(f); w.writerow(result.keys()); w.writerows(rows)
            print(name, 'rows:',len(rows),'seconds:',round(elapsed,6)); print(list(result.keys())); print(*rows[:5],sep='\n')
if __name__=='__main__': run(engine())
