"""Local Ollama reviewer; deterministic test gate, no execution of model output."""
import json, urllib.request, subprocess, sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
source=(root/"js/aes-engine.js").read_text()
test=subprocess.run(["node","tests/aes.test.cjs"],cwd=root,capture_output=True,text=True)
prompt="Review this educational AES implementation. Identify possible correctness issues, propose independent tests, and distinguish evidence from speculation. Do not claim production security.\n"+source+"\nTest output:\n"+test.stdout+test.stderr
body=json.dumps({"model":sys.argv[1] if len(sys.argv)>1 else "qwen3:4b","prompt":prompt,"stream":False}).encode()
req=urllib.request.Request("http://localhost:11434/api/generate",data=body,headers={"Content-Type":"application/json"})
with urllib.request.urlopen(req,timeout=180) as response:
    review=json.load(response)["response"]
print(json.dumps({"deterministic_gate_pass":test.returncode==0,"ai_review":review,"human_approval_required":True},indent=2))
sys.exit(test.returncode)
