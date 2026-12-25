# ECOMERE — Climate Intelligence for Human Welfare

An MVP full-stack platform connecting environmental risk, community vulnerability and evidence-informed decarbonization interventions.

## What's included

- React + TypeScript + Vite dashboard
- FastAPI backend with demo APIs
- Heat-vulnerability scoring baseline (transparent weighted index, not a trained medical or climate forecast model)
- Intervention comparison and budget-aware scenario endpoint
- Lightweight knowledge graph endpoint
- Evidence retrieval assistant with source references (keyword retrieval MVP; not an LLM)
- NASA POWER daily point-data adapter (`/api/climate/point`)
- PostgreSQL/PostGIS-ready schema
- Docker Compose for local development

## Important data note

The included Indore ward-level records and intervention values are **synthetic demonstration data**. They are not official measurements, verified emissions reductions, or claims about actual neighborhoods. Replace them with sourced datasets before presenting real-world findings. The app labels results as illustrative.

## Run locally

### Backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API docs: http://localhost:8000/docs

### Frontend

In a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173

### Docker

```bash
docker compose up --build
```

Frontend: http://localhost:5173  
API: http://localhost:8000/docs

## Architecture

```text
React / TypeScript
       |
       v
FastAPI REST API
       |
       +-- Risk baseline (weighted indicators)
       +-- Intervention portfolio scoring
       +-- Scenario calculator
       +-- Knowledge graph (NetworkX MVP)
       +-- Evidence retrieval (keyword MVP)
       |
       v
PostgreSQL + PostGIS (schema supplied; connect for persistent deployment)
```

## Next production steps

1. Replace synthetic data with cited, licensed datasets and preserve source metadata.
2. Validate spatial joins and indicator definitions with domain experts.
3. Connect PostgreSQL/PostGIS through SQLAlchemy migrations.
4. Add Neo4j only when graph traversal complexity requires it.
5. Replace keyword retrieval with embeddings + pgvector and an LLM provider; keep citations and retrieval logs.
6. Train and validate predictive models only after assembling representative labeled data.
7. Measure implemented outcomes separately from modeled potential and independently verified impact.
8. Add authentication, authorization, audit logging, rate limiting, tests and deployment secrets management.

## Project structure

```text
ECOMERE/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── data.py
│   │   ├── schemas.py
│   │   └── services/
│   │       ├── scoring.py
│   │       ├── graph.py
│   │       └── retrieval.py
│   └── requirements.txt
├── frontend/
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   └── src/
│       ├── main.tsx
│       ├── App.tsx
│       └── styles.css
├── database/schema.sql
├── docker-compose.yml
└── .env.example
```

## Real data integration

See `docs/REAL_DATA_PIPELINE.md` for the NASA POWER endpoint, request parameters, limitations and validation checklist.
