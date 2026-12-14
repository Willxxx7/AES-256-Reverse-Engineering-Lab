"""Bounded agent optimisation and tool selection; no generated code execution."""
import asyncio,json,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"advanced"))
from architect import ask
from memory import retrieve,remember
from mcp import ClientSession,StdioServerParameters
from mcp.client.stdio import stdio_client
QUESTIONS=[("AES block size in bits","128"),("AES-256 rounds","14"),("AES-256 round keys","15"),("AES-128 rounds","10"),("AES-192 rounds","12"),("AES state bytes","16"),("AES-256 key bytes","32"),("AES S-box entries","256")]
def benchmark(model,instructions,questions):
    start=time.monotonic()
    answers=[ask(model,instructions+"\nReturn only the integer: "+q).strip() for q,a in questions]
    return dict(score=sum(v==a for v,(_,a) in zip(answers,questions)),total=len(questions),answers=answers,seconds=time.monotonic()-start)
async def select_tool(model):
    choice=await asyncio.to_thread(ask,model,"Choose exactly one tool name for verifying AES correctness: known_answer or diffusion_report. Return only its name.")
    choice=choice.strip()
    if choice not in {"known_answer","diffusion_report"}:return {"denied":choice}
    async with stdio_client(StdioServerParameters(command=sys.executable,args=[str(ROOT/"mcp-server/server.py")])) as (r,w):
        async with ClientSession(r,w) as session:
            await session.initialize()
            result=await session.call_tool(choice,{})
            return {"tool":choice,"result":result.model_dump(mode="json")}
def run(models):
    results=[]
    for model in models:
        context=retrieve("AES rounds block key")
        candidate=ask(model,"Propose concise instructions for a specialist answering AES factual questions. No code or tools. Context: "+json.dumps(context))[:2000]
        baseline=benchmark(model,"Answer accurately.",QUESTIONS)
        trial=benchmark(model,candidate,QUESTIONS)
        results.append(dict(model=model,candidate=candidate,baseline=baseline,trial=trial,tool=asyncio.run(select_tool(model)),human_approval_required=True))
    remember(json.dumps(results))
    return results
if __name__=="__main__":print(json.dumps(run(sys.argv[1:] or ["qwen3:4b"]),indent=2))
