# 🌿 Animal Lens — AI Animal Classifier

## Project Structure

```
animal-classifier/
├── frontend/
│   └── index.html               # Single-file frontend (HTML + CSS + JS)
└── backend/
    ├── main.py                  # FastAPI app — /predict endpoint
    ├── render.yaml              # Render deployment config
    ├── requirements.txt         # Python dependencies
    ├── efficientnet_b2_weights.pt  # Pre-trained model weights
    ├── venv/                    # Python virtual environment (not committed)
    └── __pycache__/             # Python bytecode cache (not committed)
```

---

## Connecting Frontend & Backend

### 1. Start the backend

```bash
cd backend
venv\Scripts\activate
uvicorn main:app --reload
```

Backend runs at `http://127.0.0.1:8000`

### 2. Start the frontend

Open a second terminal:

```bash
cd frontend
py -m http.server 5500
```

### 3. Open in browser

```
http://localhost:5500/index.html
```

**Section links:**

| Section | URL |
|---|---|
| Detector | http://localhost:5500/index.html#detector |
| Species | http://localhost:5500/index.html#animals |
| How it works | http://localhost:5500/index.html#how |