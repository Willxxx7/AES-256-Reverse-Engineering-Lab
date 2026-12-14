import sqlite3
from pathlib import Path
DB=Path(__file__).with_name("memory.sqlite3")
FACTS=[("FIPS 197","AES has a 128-bit block; AES-256 uses 14 rounds and 15 round keys.","https://csrc.nist.gov/pubs/fips/197/final"),("SP 800-38D","GCM provides authenticated encryption; nonce reuse under a key must be avoided.","https://csrc.nist.gov/pubs/sp/800/38/d/final"),("FIPS 203","ML-KEM establishes a shared secret; it is not a bulk encryption cipher.","https://csrc.nist.gov/pubs/fips/203/final")]
def connect(path=DB):
    db=sqlite3.connect(path)
    db.execute("create table if not exists facts (title text primary key, body text, source text)")
    db.execute("create table if not exists runs (id integer primary key, evidence text)")
    db.executemany("insert or ignore into facts values (?,?,?)",FACTS)
    db.commit()
    return db
def retrieve(query,path=DB):
    with connect(path) as db:
        rows=db.execute("select * from facts").fetchall()
    words=set(query.lower().split())
    return sorted(rows,key=lambda r:len(words & set(r[1].lower().split())),reverse=True)[:2]
def remember(evidence,path=DB):
    with connect(path) as db:db.execute("insert into runs(evidence) values (?)",(evidence,))
