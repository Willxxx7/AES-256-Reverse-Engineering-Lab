# V4 setup
Follow the student installation guide and advanced README first. From root:
```powershell
.\.venv\Scripts\python.exe -m pip install -r advanced/requirements.txt
.\.venv\Scripts\python.exe -m pytest v4/test_v4.py
.\.venv\Scripts\python.exe v4/faults.py
.\.venv\Scripts\python.exe v4/faults.py qwen3:4b
.\.venv\Scripts\python.exe v4/agent_lab.py qwen3:4b
```
Start mission control using the existing advanced instructions. The upgraded dashboard displays live SSE events and agent timings. Agent optimisation is a separate CLI experiment; candidate prompts are benchmarked on eight fixed questions, not automatically deployed. Retrieval is keyword-based over three curated facts, not vector search. SQLite records runs locally; stored reports are not verified facts. MCP tool selection permits only two fixed read-only tools. Fault repair selects a predefined restoration in a temporary copy, never executes generated code.
## Docker
Install Docker Desktop with IT approval. Start host Ollama and configure it to be reachable from Docker according to local IT policy; do not expose it publicly. Run docker compose up --build and open http://127.0.0.1:8080. Docker connectivity has not been tested. Stop with docker compose down.
## Visual lab
Open v4/visual.html via the hosted site or local HTTP server. Compare ECB/CBC images, generate diffusion heatmap, calculate 57 × 13 in GF(2^8), vary lattice basis. Lattice illustration is not a real ML-KEM implementation; optional real experiment remains advanced/pqc.py.
