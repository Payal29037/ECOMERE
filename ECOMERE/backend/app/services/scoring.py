from itertools import combinations
from typing import Any

def vulnerability_score(location: dict[str, Any]) -> float:
    """
    Transparent illustrative index. Inputs are normalized 0..1.
    Green cover is inverted because lower cover is treated as greater exposure.
    This is a screening index, not a validated epidemiological prediction.
    """
    score = (
        0.35 * location["heat_index"]
        + 0.25 * location["population_exposure"]
        + 0.20 * location["energy_stress"]
        + 0.10 * location["air_quality_stress"]
        + 0.10 * (1 - location["green_cover"])
    )
    return round(score * 100, 1)

def rank_interventions(interventions: list[dict], weights: dict) -> list[dict]:
    total = sum(weights[k] for k in ["carbon", "welfare", "equity", "access"])
    if total <= 0:
        total = 1
    ranked = []
    for item in interventions:
        benefit = sum(
            weights[k] * item[k] for k in ["carbon", "welfare", "equity", "access"]
        ) / total
        score = benefit - weights["cost_penalty"] * item["cost"] * 0.25
        ranked.append({**item, "priority_score": round(score, 2)})
    return sorted(ranked, key=lambda x: x["priority_score"], reverse=True)

def optimize_portfolio(interventions: list[dict], budget_lakh: float, weights: dict) -> dict:
    """
    Exhaustive subset search is adequate for a small MVP catalogue.
    Replace with an integer optimizer for larger catalogues and constraints.
    """
    ranked = {x["id"]: x for x in rank_interventions(interventions, weights)}
    best = {"items": [], "cost_lakh": 0.0, "score": 0.0}
    for r in range(1, len(interventions) + 1):
        for subset in combinations(interventions, r):
            cost = sum(x["cost_lakh"] for x in subset)
            if cost <= budget_lakh:
                score = sum(ranked[x["id"]]["priority_score"] for x in subset)
                if score > best["score"]:
                    best = {
                        "items": [ranked[x["id"]] for x in subset],
                        "cost_lakh": round(cost, 2),
                        "score": round(score, 2)
                    }
    best["estimated_co2e_tonnes"] = round(sum(x["co2_tonnes"] for x in best["items"]), 1)
    best["estimated_beneficiaries"] = sum(x["beneficiaries"] for x in best["items"])
    best["budget_remaining_lakh"] = round(budget_lakh - best["cost_lakh"], 2)
    best["label"] = "Illustrative scenario estimate; not a verified impact claim."
    return best
