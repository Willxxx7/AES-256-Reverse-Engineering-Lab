# Multi-agent cryptographic engineering team
Install Node.js, Python and Ollama. From the repository root:
```powershell
ollama pull qwen3:4b
python ai-agents/team.py --model qwen3:4b
```
Ollama must be running locally. Four specialist roles run sequentially, sharing previous reports and actual Node test evidence. They may use the same model; role separation does not guarantee independent reasoning. The orchestrator writes agent-report.json. No generated code is executed and no agent can approve release. A failed test or incomplete review returns a nonzero exit code.
## Student tasks
Compare specialist findings, identify correlated errors, verify one proposed test independently, deliberately introduce a local regression and compare reports, then revert it. Record model version, commit SHA, test output and human approval rationale. Never supply real keys.
## MCP
The existing local MCP server is separate; this team does not yet call MCP tools directly.
