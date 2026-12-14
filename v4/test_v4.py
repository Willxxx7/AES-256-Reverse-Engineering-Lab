from memory import retrieve,remember,connect
from faults import run
def test_memory(tmp_path):
    p=tmp_path/"test.db"
    assert retrieve("AES rounds",p)[0][0]=="FIPS 197"
    remember("test evidence",p)
    with connect(p) as db:assert db.execute("select evidence from runs").fetchone()[0]=="test evidence"
def test_mutation():
    r=run()
    assert r["mutant_detected"] and r["repair_pass"]
