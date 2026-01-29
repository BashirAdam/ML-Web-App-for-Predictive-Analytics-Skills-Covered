# Multi-stage build for optimal image size

# Stage 1: Build backend
FROM python:3.10-slim as backend-builder

WORKDIR /app/backend

COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ .

# Stage 2: Build frontend
FROM node:18-alpine as frontend-builder

WORKDIR /app/frontend

COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci

COPY frontend/ .
RUN npm run build

# Stage 3: ML model training
FROM python:3.10-slim as ml-builder

WORKDIR /app/ml_model

COPY ml_model/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ml_model/ .
RUN python src/train.py

# Stage 4: Runtime
FROM python:3.10-slim

WORKDIR /app

# Install runtime dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy ML model from builder
COPY --from=ml-builder /app/ml_model/models/ ./ml_model/models/

# Copy backend from builder
COPY --from=backend-builder /app/backend/ ./backend/
COPY backend/requirements.txt ./backend/requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r ./backend/requirements.txt

# Copy frontend build from builder
COPY --from=frontend-builder /app/frontend/dist/ ./frontend/dist/

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/ || exit 1

# Set environment variables
ENV PYTHONUNBUFFERED=1
ENV LOG_LEVEL=INFO

# Expose ports
EXPOSE 8000

# Run backend
CMD ["python", "-m", "uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
