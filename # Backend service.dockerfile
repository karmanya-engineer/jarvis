# Voice Assistant Backend
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies for voice processing
RUN apt-get update && apt-get install -y \
    libsndfile1 \
    espeak \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ /app/backend/
COPY data/ /app/data/

ENV PYTHONPATH=/app
ENV LC_ALL=C.UTF-8
ENV LANG=C.UTF-8

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "4", "backend.server:app"]