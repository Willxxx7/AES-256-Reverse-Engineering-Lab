# Local advanced laboratory
Requires Python 3.10+, Node.js 22 and optionally Ollama.
```powershell
git clone https://github.com/Willxxx7/AES-256-Reverse-Engineering-Lab.git
cd AES-256-Reverse-Engineering-Lab
py -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
node tests/aes.test.cjs
.venv\Scripts\python.exe python/aes_lab.py
.venv\Scripts\python.exe python/ml_lab.py
```
For MCP: configure a compatible local MCP client with command pointing to the absolute .venv/Scripts/python.exe path and argument pointing to the absolute mcp-server/server.py path. Transport is stdio. Only two fixed-input read-only tools are exposed.
For AI review: install Ollama, run ollama pull qwen3:4b, then run .venv\Scripts\python.exe ai-agents/review.py qwen3:4b. The reviewer does not execute generated code. Its opinion is not a security certificate.
GitHub Pages hosts the browser laboratory only; Python, MCP and Ollama run locally. ECB here is a single-block reference primitive, not a recommended mode for messages. Never enter real secrets.
