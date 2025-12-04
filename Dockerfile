# Use Python 3.11 slim image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV STREAMLIT_SERVER_PORT=8502
ENV STREAMLIT_SERVER_ADDRESS=0.0.0.0
ENV API_URL=http://localhost:8888

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY app.py .
COPY api.py .
COPY best_mlp.keras .
COPY scaler.joblib .
COPY README.md .

# Expose ports
# 8888 for FastAPI
# 8502 for Streamlit
EXPOSE 8888 8502

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8888/health || exit 1

# Run both services (FastAPI and Streamlit)
# Note: In production, run these separately in different containers
CMD ["sh", "-c", "python api.py & streamlit run app.py"]
