# AthleteGuard – AI Drug Safety & Health Risk Prediction System

A full‑stack clinical intelligence web app that helps analyze **drug safety risk** (danger level, severe case estimation, organ risk signals, and hospital progression timeline) using curated adverse event datasets.

This repository contains:

- **Backend:** FastAPI service that serves risk analytics from CSV datasets
- **Frontend:** React + Vite UI that consumes the FastAPI endpoints

## Key Features

- **Top dangerous drugs** leaderboard
- **Drug risk profile**
  - Risk score
  - Danger level classification
  - Total reports and severe case estimation
  - Common side effects and life‑threatening risks
- **Organ risk map** (simple NLP keyword matching over staged effects)
- **Hospital week‑wise progression timeline**
- **Medical decision engine** (rule-based decision output)

## Tech Stack

- **Frontend:** React, Vite
- **Backend:** FastAPI, Uvicorn
- **Data/ML utilities:** pandas, joblib

## Project Structure

```text
AthleteGuard-AI-Drug-Safety-Health-Risk-Prediction-System/
  backend/
    main.py
    data/
      ATHLETE_DANGER_RANKING.csv
      HARM_DETAILS.csv
      FATAL_FINAL.csv
      SIDE_EFFECT_STAGES.csv
  frontend/
    package.json
    vite.config.js
    src/
      App.jsx
```

## Getting Started

### 1) Backend (FastAPI)

#### Prerequisites

- Python 3.9+ recommended

#### Install dependencies

From the repository root:

```bash
pip install fastapi uvicorn pandas joblib
```

#### Run the API server

Run from the `backend` folder (important because the API reads CSV files with relative paths):

```bash
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

#### Verify

Open:

- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/docs` (Swagger UI)

### 2) Frontend (React + Vite)

#### Prerequisites

- Node.js 18+ recommended

#### Install and run

From the `frontend` folder:

```bash
npm install
npm run dev
```

Vite will start the UI (typically on `http://localhost:5173`).

## API Endpoints

The frontend calls the backend at:

- Base URL: `http://127.0.0.1:8000`

Available endpoints (from `backend/main.py`):

- `GET /`
  - Health check
- `GET /top-dangerous?n=10`
  - Returns the top `n` drugs by risk score
- `GET /drug/{name}`
  - Returns the risk profile for a given drug name
- `GET /organ-risk/{drug}`
  - Returns detected organs at risk
- `GET /hospital-timeline/{drug}`
  - Returns week-wise hospital progression signals
- `GET /medical-decision/{drug}`
  - Returns a rule-based clinical decision output

## Notes / Troubleshooting

- **Run backend from `backend/`:** The backend loads CSV files using paths like `data/...csv`. If you run Uvicorn from the repository root, it may fail to locate the datasets.
- **CORS:** The backend is configured with permissive CORS (`allow_origins=["*"]`) for local development.
- **Drug name matching:**
  - `/drug/{name}` uses a `contains` search and normalizes dataset names to uppercase.
  - Other endpoints expect an exact uppercase match internally.

## Roadmap Ideas (Optional)

- Add a backend `requirements.txt`
- Add a frontend `.env` for configurable API base URL instead of a hardcoded `http://127.0.0.1:8000`
- Add Docker / docker-compose for one-command startup
- Add tests for API endpoints and data loading

## License

Add a license file if you plan to distribute this project.
