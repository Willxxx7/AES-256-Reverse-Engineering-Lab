"""Local live mission control. No generated code execution."""
import asyncio,json,time,sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import HTMLResponse,StreamingResponse
from agent_tools import evidence
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"ai-agents"))
from team import ask,ROLES
app=FastAPI()
@app.get("/",response_class=HTMLResponse)
def home():
    return """<html><title>AI Mission Control</title><body style='background:#102536;color:white;font:18px system-ui;padding:30px'><h1>Live AI Mission Control</h1><p>Local Ollama + MCP evidence. No automatic release.</p><button onclick="this.disabled=true;let s=new EventSource('/run');s.onmessage=e=>{document.querySelector('pre').textContent+=e.data+'\\n';if(JSON.parse(e.data).done)s.close()};s.onerror=()=>s.close()">Run team</button><pre style='white-space:pre-wrap'></pre></body></html>"""
@app.get("/run")
async def run():
    async def events():
        def event(**data):return "data: "+json.dumps(data)+"\n\n"
        try:
            yield event(stage="MCP",status="collecting evidence")
            tools=await evidence()
            yield event(stage="MCP",evidence=tools)
            proc=await asyncio.create_subprocess_exec("node","tests/aes.test.cjs",cwd=ROOT,stdout=asyncio.subprocess.PIPE,stderr=asyncio.subprocess.PIPE)
            out,err=await asyncio.wait_for(proc.communicate(),60)
            test={"exit_code":proc.returncode,"stdout":out.decode(),"stderr":err.decode(),"mcp":tools}
            history=[]
            source=(ROOT/"js/aes-engine.js").read_text()
            for role,task in ROLES:
                yield event(stage=role,status="running")
                start=time.monotonic()
                report=await asyncio.to_thread(ask,"qwen3:4b",role,task,source,test,history)
                history.append({"agent":role,"report":report})
                yield event(stage=role,seconds=round(time.monotonic()-start,2),report=report)
            yield event(done=True,test_pass=proc.returncode==0,human_approval_required=True)
        except Exception as exc:
            yield event(done=True,error=str(exc))
    return StreamingResponse(events(),media_type="text/event-stream")
