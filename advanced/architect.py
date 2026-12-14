import os
"""Propose agent configurations; benchmark fixed-answer tasks across models."""
import json,sys,time,urllib.request
def ask(model,prompt):
    req=urllib.request.Request(os.environ.get("OLLAMA_URL","http://127.0.0.1:11434").rstrip("/")+"/api/generate",data=json.dumps(dict(model=model,prompt=prompt,stream=False)).encode(),headers={"Content-Type":"application/json"})
    with urllib.request.urlopen(req,timeout=180) as r:return json.load(r)["response"]
def main():
    models=sys.argv[1:] or ["qwen3:4b"]
    tasks=[("AES-256 number of rounds? Return only integer.","14"),("AES block size in bits? Return only integer.","128"),("AES-256 number of round keys? Return only integer.","15")]
    for model in models:
        start=time.monotonic()
        answers=[ask(model,q).strip() for q,a in tasks]
        print(json.dumps(dict(model=model,answers=answers,exact_matches=sum(v==a for v,(_,a) in zip(answers,tasks)),seconds=time.monotonic()-start)))
    print(ask(models[0],"Propose three specialist cryptography review agent configurations as JSON with role, instructions and evaluation criteria. No executable code or tools. Human approval required."))
if __name__=="__main__":main()
