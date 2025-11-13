# Phishing Scanner Environment

This project provides a lightweight FastAPI service that uses a Hugging Face Transformers text-classification model  to detect phishing content in text. It exposes a /scan endpoint that accepts a text payload and returns the predicted label, confidence score, and raw model output. The service can run a local model containerized with Docker, or be configured via environment variables to call the Hugging Face Inference API instead.

# Build locally
docker build -t phishing-scanner:latest .

# Run
docker run --rm -p 8000:8000 --name phishing-scanner phishing-scanner:latest

# OR with environment variables...use HF Inference API instead of local model
docker run --rm -p 8000:8000 \
  -e USE_HF_INFERENCE_API=true \
  -e HF_API_TOKEN="hf_XXXXXXXXXXXXXXXX" \
  --name phishing-scanner-hf phishing-scanner:latest

# Development with docker-compose (live code mount)
cp .env.example .env
# edit .env as needed
docker-compose up --build
