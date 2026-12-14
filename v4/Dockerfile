FROM python:3.12-slim
RUN apt-get update && apt-get install -y --no-install-recommends nodejs && rm -rf /var/lib/apt/lists/*
WORKDIR /lab
COPY . .
RUN pip install --no-cache-dir -r advanced/requirements.txt
WORKDIR /lab/advanced
CMD ["python","-m","uvicorn","mission:app","--host","0.0.0.0","--port","8080"]
