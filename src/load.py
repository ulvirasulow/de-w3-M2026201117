import csv
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal
from sqlalchemy import text
from common import ROOT, SID, DOMAIN, engine
from scd import build_versions

def read(name):
    with (ROOT / 'data' / f'{DOMAIN}_{name}_{SID}.csv').open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

def insert(conn, table, rows):
    # Table and column names are internal constants; all data values are bound.
    if rows:
        cols = list(rows[0])
        stmt = f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({', '.join(':'+c for c in cols)})"
        for i in range(0, len(rows), 1000):
            conn.execute(text(stmt), rows[i:i+1000])

def load(db):
    people, items, events, changes = [read(n) for n in ('people','items','events','changes')]
    start = min(e['event_date'] for e in events)
    end = max(e['event_date'] for e in events)
    versions = build_versions(people, changes, start)
    lookup = defaultdict(list)
    for v in versions: lookup[v['person_id']].append(v)
    branches = {name:i for i,name in enumerate(sorted({p['branch'] for p in people} | {e['branch'] for e in events} | {c['new_branch'] for c in changes}),1)}
    prices = {int(i['item_id']):int(Decimal(i['price'])*100) for i in items}
    dates = []
    d = date.fromisoformat(start)
    while d <= date.fromisoformat(end):
        dates.append(dict(date_key=d.isoformat(),year_no=d.year,month_no=d.month,month_label=d.strftime('%Y-%m')))
        d += timedelta(days=1)
    facts = []
    for e in events:
        pid, iid, qty = int(e['person_id']), int(e['item_id']), int(e['quantity'])
        matches = [v for v in lookup[pid] if v['valid_from'] <= e['event_date'] < v['valid_to']]
        assert len(matches)==1
        facts.append(dict(event_id=int(e['event_id']),person_key=matches[0]['person_key'],item_key=iid,branch_key=branches[e['branch']],date_key=e['event_date'],quantity=qty,revenue_cents=qty*prices[iid]))
    with db.begin() as conn:
        for table in ('fact_event','dim_person','dim_item','dim_branch','dim_date'):
            conn.execute(text(f'DROP TABLE IF EXISTS {table}'))
        for stmt in (ROOT/'schema.sql').read_text(encoding='utf-8').split(';'):
            if stmt.strip(): conn.execute(text(stmt))
        insert(conn,'dim_date',dates)
        insert(conn,'dim_branch',[dict(branch_key=k,branch_name=n) for n,k in branches.items()])
        insert(conn,'dim_item',[dict(item_key=int(i['item_id']),item_id=int(i['item_id']),title=i['title'],category=i['category'],price_cents=prices[int(i['item_id'])]) for i in items])
        insert(conn,'dim_person',versions)
        insert(conn,'fact_event',facts)
        for table in ('dim_date','dim_branch','dim_item','dim_person','fact_event'):
            print(table, conn.execute(text(f'SELECT COUNT(*) FROM {table}')).scalar_one())
    print('Change rows:',len(changes),'SCD versions:',len(versions),'Additional versions:',len(versions)-len(people))
    print('Date range:',start,end,'Branches:',branches)

if __name__ == '__main__': load(engine())
