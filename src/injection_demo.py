# Deliberately vulnerable example only in an isolated, disposable in-memory database.
from sqlalchemy import create_engine, text

def main():
    db=create_engine('duckdb:///:memory:')
    with db.begin() as c:
        c.execute(text('CREATE TABLE demo(branch VARCHAR)'))
        c.execute(text('INSERT INTO demo VALUES (:branch)'), [{'branch':'Yasamal'},{'branch':'Xətai'},{'branch':'Nəsimi'}])
        value="' OR '1'='1"
        unsafe=c.execute(text("SELECT branch FROM demo WHERE branch = '"+value+"'")).fetchall()
        safe=c.execute(text('SELECT branch FROM demo WHERE branch = :branch'),{'branch':value}).fetchall()
        print('Input:',value,'\nUnsafe:',unsafe,'\nSafe:',safe)
        assert len(unsafe)==3 and not safe
if __name__=='__main__': main()
