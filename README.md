# Aria API (FastAPI minimal)

Endpoints
- GET /health -> {status, time}
- POST /aria/ask -> {answer}

## Run locally
```
pip install -r requirements.txt
uvicorn main:app --reload
# open http://127.0.0.1:8000/docs
```

## One-click deploy

### Render
- Click the "Deploy to Render" button below or create a new Web Service from this repo. Select build command "pip install -r requirements.txt" and start command "uvicorn main:app --host 0.0.0.0 --port $PORT".

### Railway
- Click the "Deploy on Railway" button or create a new service from this repo. Railway auto-detects the Procfile.

## CORS
CORS is open to all origins for demo. Lock to your domain in production.
