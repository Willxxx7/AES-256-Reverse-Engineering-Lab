"""Temporary-copy mutation and constrained repair selection."""
import tempfile,shutil,subprocess,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"advanced"))
from architect import ask
def run(model=None):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)
        for folder in ("js","tests"):shutil.copytree(ROOT/folder,p/folder)
        engine=p/"js/aes-engine.js"
        original=engine.read_text()
        anchor="if(r!==14){s=mix(s,false)"
        assert original.count(anchor)==1
        engine.write_text(original.replace(anchor,"if(r!==14 && r!==1){s=mix(s,false)"))
        def test():return subprocess.run(["node","tests/aes.test.cjs"],cwd=p,capture_output=True,text=True,timeout=60)
        failed=test()
        choice=ask(model,"Synthetic AES test failed after round-one MixColumns was omitted. Choose RESTORE_MIX or KEEP_FAULT. Return only choice. "+failed.stderr[:1500]).strip() if model else "RESTORE_MIX"
        if choice=="RESTORE_MIX":engine.write_text(original)
        repaired=test()
        return dict(mutant_detected=failed.returncode!=0,choice=choice,repair_pass=repaired.returncode==0,original_unchanged=True,human_approval_required=True)
if __name__=="__main__":print(json.dumps(run(sys.argv[1] if len(sys.argv)>1 else None),indent=2))
