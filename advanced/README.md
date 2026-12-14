# Advanced engineering lab
From repository root on Windows, after student setup:
```powershell
.\.venv\Scripts\python.exe -m pip install -r advanced/requirements.txt
.\.venv\Scripts\python.exe -m pytest advanced/test_experiments.py
.\.venv\Scripts\python.exe advanced/crypto_modes.py
.\.venv\Scripts\python.exe advanced/defence.py
.\.venv\Scripts\python.exe advanced/architect.py qwen3:4b
cd advanced
..\.venv\Scripts\python.exe -m uvicorn mission:app --host 127.0.0.1 --port 8080
```
Open http://127.0.0.1:8080. Start Ollama first. Live events use SSE, not WebSockets. MCP evidence is collected through a fixed allowlist before agents review it; agents do not select tools autonomously. The architect proposes configurations only. Benchmark accepts multiple installed model names; three exact-answer questions are a starter benchmark, not a comprehensive evaluation.
Optional PQC: install liboqs and its official Python bindings following https://github.com/open-quantum-safe/liboqs-python (not the unrelated oqs package), then run advanced/pqc.py from root. Native installation may require IT assistance.
## Student workbook
Record hypotheses, commands, commit SHA, outputs and evaluation for each task:
1. Compare ECB/CBC/CTR repeated blocks and GCM tamper rejection.
2. Explain ML held-out error and MPC horizon/cost; compare alternative cost weights.
3. Inspect MCP evidence and identify trust boundaries.
4. Compare agent reports against deterministic tests.
5. Compare two installed models; improve the benchmark with independently checked questions.
6. Evaluate proposed agent configurations before approving any.
7. Investigate ML-KEM shared-secret agreement and distinguish KEM from encryption.
8. Introduce a local test regression, record failure, revert and retest.
Lecturer: assess reproducibility, evidence quality and critical evaluation rather than AI-generated prose. No real secrets or live network defence actions.
