"""Actual MCP stdio client; fixed allowlist."""
from pathlib import Path
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
async def evidence():
    path=Path(__file__).resolve().parents[1]/"mcp-server/server.py"
    async with stdio_client(StdioServerParameters(command=sys.executable,args=[str(path)])) as (read,write):
        async with ClientSession(read,write) as session:
            await session.initialize()
            return {name:(await session.call_tool(name,{})).model_dump(mode="json") for name in ("known_answer","diffusion_report")}
