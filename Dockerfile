FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY server.py .

# Google Cloud Run injects the PORT environment variable
ENV PORT=8080

# Run with uvicorn, binding to the generic host and the injected port
CMD uvicorn server:mcp.sse_app --host 0.0.0.0 --port $PORT