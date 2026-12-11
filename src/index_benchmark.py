from time import perf_counter
from statistics import mean
from sqlalchemy import text
from common import ROOT,engine,sql
from analytics import NAMES

def measure(conn,name):
    times=[]
    for _ in range(3):
        start=perf_counter(); conn.execute(text(sql(name))).fetchall(); times.append(perf_counter()-start)
    return mean(times)

def main():
    with engine().begin() as conn:
        for name in ('item','date','branch','person'):
            conn.execute(text(f'DROP INDEX IF EXISTS idx_fact_{name}'))
        before={name:measure(conn,name) for name in NAMES[:-1]}
        slow=max(before,key=before.get)
        query=sql(slow).strip().rstrip(';')
        plan1=conn.execute(text('EXPLAIN ANALYZE '+query)).fetchall()
        for stmt in sql('f_index.sql').split(';'):
            if stmt.strip(): conn.execute(text(stmt))
    with engine().connect() as conn:
        plan2=conn.execute(text('EXPLAIN ANALYZE '+query)).fetchall()
        after=measure(conn,slow)
    report=f'Slowest: {slow}\nAll baseline seconds: {before}\nBefore: {before[slow]:.6f} s\nAfter: {after:.6f} s\n\nBEFORE PLAN\n'+ '\n'.join(str(r[-1]) for r in plan1)+'\nAFTER PLAN\n'+'\n'.join(str(r[-1]) for r in plan2)
    (ROOT/'results/index_benchmark.txt').write_text(report,encoding='utf-8'); print(report)
if __name__=='__main__': main()
