import sqlite3
from pandas.errors import DatabaseError

def get_db_conn():
    conn=sqlite3.connect('database.db')
    conn.row_factory=sqlite3.Row
    return conn

def init_db():
    conn=get_db_conn()
    try:
        conn.execute("""
        CREATE TABLE IF NOT EXIST items(
            id integer primary key autoincremenet,
            name varchar(100) not null, 
            description TEXT
        )
        """)
        conn.commit()
    except DatabaseError as e:
        print(e)
    finally:
        conn.close()
        
if __name__=="main":
    init_db()