from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.data import LOCATIONS, INTERVENTIONS
from app.schemas import ScenarioRequest
from app.services.scoring import vulnerability_score, rank_interventions, optimize_portfolio
from app.services.graph import graph_payload
from app.services.retrieval import answer_query
from app.services.nasa_power import fetch_daily_point, NASADataError

app = FastAPI(
    title="ECOMERE API",
    description="Climate intelligence for human welfare — hackathon MVP",
    version="0.1.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"name": "ECOMERE", "tagline": "A Smarter Planet. A Fairer Future.", "status": "running"}

@app.get("/api/health")
def health():
    return {"status": "healthy", "version": "0.1.0"}

@app.get("/api/overview")
def overview():
    risks = [{**loc, "vulnerability_score": vulnerability_score(loc)} for loc in LOCATIONS]
    return {
        "project": "ECOMERE",
        "pilot": "Indore, India",
        "locations": risks,
        "average_vulnerability": round(sum(x["vulnerability_score"] for x in risks) / len(risks), 1),
        "intervention_count": len(INTERVENTIONS),
        "data_status": "SYNTHETIC DEMO DATA — not official measurements"
    }

@app.get("/api/locations")
def locations():
    return [{**x, "vulnerability_score": vulnerability_score(x)} for x in LOCATIONS]

@app.get("/api/interventions")
def interventions():
    return INTERVENTIONS

@app.post("/api/scenario")
def scenario(request: ScenarioRequest):
    weights = request.weights.model_dump()
    ranked = rank_interventions(INTERVENTIONS, weights)
    portfolio = optimize_portfolio(INTERVENTIONS, request.budget_lakh, weights)
    return {"ranked_interventions": ranked, "portfolio": portfolio, "weights": weights}

@app.get("/api/graph")
def graph():
    return graph_payload()

@app.get("/api/ask")
def ask(q: str):
    return answer_query(q)


@app.get("/api/climate/point")
def climate_point(
    latitude: float = 22.7196,
    longitude: float = 75.8577,
    start: str = "20260101",
    end: str = "20260107",
    parameters: str = "T2M,RH2M,WS10M,PRECTOTCORR",
):
    """Fetch daily NASA POWER data for a point; defaults to central Indore coordinates."""
    from fastapi import HTTPException
    try:
        return fetch_daily_point(
            latitude=latitude,
            longitude=longitude,
            start=start,
            end=end,
            parameters=[x.strip().upper() for x in parameters.split(",") if x.strip()],
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except NASADataError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
