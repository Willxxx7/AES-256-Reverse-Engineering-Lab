# Student installation guide — Windows 11
Start here. The browser laboratory needs no installation: https://willxxx7.github.io/AES-256-Reverse-Engineering-Lab/

## 1. Install the software
Use college-approved installations; ask your lecturer or IT if installation is blocked.

| Software | Purpose | Download |
|---|---|---|
| Git | Clone and update the repository | https://git-scm.com/download/win |
| VS Code | Edit code and use PowerShell | https://code.visualstudio.com/ |
| Python 3.12 (recommended) | Python, ML and MCP experiments | https://www.python.org/downloads/ |
| Node.js 22 or compatible newer LTS | JavaScript tests | https://nodejs.org/ |
| Ollama | Local AI agents | https://ollama.com/download/windows |
| MCP-compatible client (optional) | Connect to the local MCP tools | https://modelcontextprotocol.io/ |

Python 3.10+ is the documented minimum; 3.12 is a suggested baseline. Ollama is needed only for AI exercises. A GPU is optional; CPU inference can be slow. Allow several GB of free disk space for the model and dependencies. Restart VS Code after installation.

Optional Windows Package Manager commands (run only with permission):
```powershell
winget install --id Git.Git -e
winget install --id Microsoft.VisualStudioCode -e
winget install --id Python.Python.3.12 -e
winget install --id OpenJS.NodeJS.LTS -e
winget install --id Ollama.Ollama -e
```
Check the installed versions:
```powershell
git --version
py -3.12 --version
node --version
npm.cmd --version
ollama --version
```

## 2. Clone and open the project
```powershell
git clone https://github.com/Willxxx7/AES-256-Reverse-Engineering-Lab.git
cd AES-256-Reverse-Engineering-Lab
code .
```
If already cloned, open that folder and use git pull (commit or save local work first). Run subsequent commands from the repository root.

## 3. Install Python dependencies
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
```
cryptography provides the independent AES reference; scikit-learn provides machine learning; mcp provides the MCP server SDK. Explicitly using the virtual environment Python avoids PowerShell activation policy issues. No npm install is required for the current Node tests.

## 4. Run the website locally
```powershell
.\.venv\Scripts\python.exe -m http.server 8000 --bind 127.0.0.1
```
Open http://127.0.0.1:8000/ in Edge or Chrome. Keep the terminal open; Ctrl+C stops the server. Use a second terminal for other experiments.

## 5. Verify AES and run ML
```powershell
node tests/aes.test.cjs
.\.venv\Scripts\python.exe python/aes_lab.py
.\.venv\Scripts\python.exe python/ml_lab.py
```
Expected Node result: known-answer and 100 differential round-trip tests passed. Python prints diffusion statistics; ML prints a confusion matrix and classification report. The synthetic ML dataset is not a key-recovery experiment.

## 6. Run the AI reviewer and multi-agent team
Start Ollama from the Windows app, then:
```powershell
ollama pull qwen3:4b
ollama list
.\.venv\Scripts\python.exe ai-agents/review.py qwen3:4b
.\.venv\Scripts\python.exe ai-agents/team.py --model qwen3:4b
```
The first download needs internet access. If the local service is not running, start Ollama or run ollama serve in a separate terminal (not if already running). Four sequential specialist reviews may take several minutes. The team writes agent-report.json in the current folder. Open section 09 of the website and import that file. AI opinions are not verified facts; release approval remains human.

## 7. MCP tools (optional advanced activity)
The MCP server uses stdio, not a browser URL. In a compatible MCP client's server configuration use the absolute Python executable and server script paths. Obtain them with:
```powershell
(Resolve-Path .venv\Scripts\python.exe).Path
(Resolve-Path mcp-server\server.py).Path
```
Example configuration for clients supporting mcpServers:
```json
{"mcpServers":{"aes-lab":{"command":"C:/YOUR/PATH/AES-256-Reverse-Engineering-Lab/.venv/Scripts/python.exe","args":["C:/YOUR/PATH/AES-256-Reverse-Engineering-Lab/mcp-server/server.py"]}}}
```
Replace both example paths. Client configuration formats vary. Connect and inspect known_answer and diffusion_report. The current multi-agent team does not call these tools automatically.

## 8. Troubleshooting
- Command not recognised: restart VS Code and check installation/PATH.
- Python not found: use py -0p to list installations; install an approved Python version.
- ModuleNotFoundError: use the .venv Python and reinstall requirements.
- Port 8000 occupied: choose 8001 and open the corresponding URL.
- Ollama connection refused: start the local service.
- Model missing: run ollama pull qwen3:4b.
- Slow AI: allow more time or ask your lecturer about a smaller model; record the model used.
- Test failure: capture the output and investigate rather than bypassing the test.
- College network blocks downloads: ask IT; do not bypass restrictions.

## 9. Evidence checklist
- [ ] Software versions and Git commit (git rev-parse HEAD)
- [ ] Local website screenshot and known-answer result
- [ ] Node test output and Python diffusion results
- [ ] ML confusion matrix and explanation of limitations
- [ ] AI report and independently verified findings
- [ ] MCP tool output if assigned
- [ ] GitHub Actions results and human review decision

Never enter real secrets. This is an educational single-block AES laboratory, not production encryption. GitHub Pages cannot execute the local Python or Ollama services. See [advanced tasks](challenges/README.md) and [agent documentation](ai-agents/README.md).

## 10. Advanced research modules
Follow [advanced setup and workbook](advanced/README.md) for FastAPI, live mission control, ML/MPC, agent benchmarking and optional ML-KEM. These require additional dependencies.
