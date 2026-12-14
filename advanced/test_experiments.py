from crypto_modes import experiment
from defence import simulate
def test_modes():
    r=experiment()
    assert r["ECB"]["unique_blocks"]==1
    assert r["GCM_tamper_rejected"]
def test_defence():
    r=simulate()
    assert len(r["simulation"])==7
    assert all(0<=x["action"]<=2 for x in r["simulation"])
