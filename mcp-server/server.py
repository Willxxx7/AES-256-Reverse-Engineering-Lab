"""Local, read-only MCP tools for fixed public test data."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"python"))
from aes_lab import encrypt,avalanche
from mcp.server.fastmcp import FastMCP
mcp=FastMCP("AES educational laboratory")
@mcp.tool()
def known_answer() -> dict:
    """Verify the public AES-256 known-answer vector."""
    actual=encrypt(bytes.fromhex("00112233445566778899aabbccddeeff"),bytes(range(32))).hex()
    expected="8ea2b7ca516745bfeafc49904b496089"
    return {"actual":actual,"expected":expected,"pass":actual==expected}
@mcp.tool()
def diffusion_report() -> dict:
    """Measure diffusion using fixed synthetic public inputs."""
    return avalanche(bytes(16),bytes(range(32)))
if __name__=="__main__":
    mcp.run(transport="stdio")
