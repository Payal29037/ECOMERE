"""
Synthetic demo data for ECOMERE.
Replace with verified, sourced city/ward datasets before real-world use.
All numeric values are illustrative and intentionally labeled as such.
"""

LOCATIONS = [
    {
        "id": "ward-demo-01", "name": "Central Indore (Demo Zone)",
        "lat": 22.7196, "lng": 75.8577, "heat_index": 0.82,
        "green_cover": 0.18, "population_exposure": 0.76,
        "energy_stress": 0.71, "air_quality_stress": 0.58
    },
    {
        "id": "ward-demo-02", "name": "East Indore (Demo Zone)",
        "lat": 22.7280, "lng": 75.9000, "heat_index": 0.74,
        "green_cover": 0.24, "population_exposure": 0.68,
        "energy_stress": 0.62, "air_quality_stress": 0.64
    },
    {
        "id": "ward-demo-03", "name": "South Indore (Demo Zone)",
        "lat": 22.6800, "lng": 75.8700, "heat_index": 0.61,
        "green_cover": 0.32, "population_exposure": 0.55,
        "energy_stress": 0.48, "air_quality_stress": 0.51
    },
]

INTERVENTIONS = [
    {
        "id": "cool_roofs", "name": "Cool roofs",
        "description": "Reflective roof treatments to reduce roof heat absorption.",
        "carbon": 68, "welfare": 76, "equity": 80, "access": 72,
        "cost": 42, "cost_lakh": 4.2, "co2_tonnes": 18,
        "beneficiaries": 850, "evidence": "E-COOL-01"
    },
    {
        "id": "solar_cooling", "name": "Solar-powered community cooling",
        "description": "Solar-supported cooling spaces in accessible public facilities.",
        "carbon": 82, "welfare": 91, "equity": 94, "access": 90,
        "cost": 70, "cost_lakh": 7.0, "co2_tonnes": 26,
        "beneficiaries": 1200, "evidence": "E-SOLAR-01"
    },
    {
        "id": "urban_greening", "name": "Urban greening",
        "description": "Tree canopy and shade improvements in suitable public spaces.",
        "carbon": 48, "welfare": 86, "equity": 78, "access": 74,
        "cost": 35, "cost_lakh": 3.5, "co2_tonnes": 8,
        "beneficiaries": 950, "evidence": "E-GREEN-01"
    },
    {
        "id": "efficient_cooling", "name": "Efficient cooling upgrades",
        "description": "Efficient cooling equipment and basic building improvements.",
        "carbon": 77, "welfare": 73, "equity": 67, "access": 70,
        "cost": 55, "cost_lakh": 5.5, "co2_tonnes": 22,
        "beneficiaries": 620, "evidence": "E-EFF-01"
    }
]

EVIDENCE = [
    {
        "id": "E-COOL-01", "title": "Cool roofs and building heat mitigation",
        "publisher": "ECOMERE demo evidence catalogue",
        "summary": "Reflective roofs can reduce roof surface temperatures and may reduce indoor heat gain. Outcomes depend on climate, building design, installation quality and occupancy.",
        "url": "https://www.energy.gov/energysaver/cool-roofs",
        "tags": ["cool roofs", "heat", "buildings", "energy"]
    },
    {
        "id": "E-SOLAR-01", "title": "Solar energy and distributed electricity",
        "publisher": "International Energy Agency",
        "summary": "Distributed solar can contribute to cleaner electricity supply. Community cooling outcomes also depend on storage, grid connection, maintenance and equitable access.",
        "url": "https://www.iea.org/energy-system/renewables/solar-pv",
        "tags": ["solar", "renewable energy", "cooling", "energy access"]
    },
    {
        "id": "E-GREEN-01", "title": "Urban green infrastructure and heat adaptation",
        "publisher": "World Health Organization",
        "summary": "Urban green spaces can support health and environmental quality. Benefits depend on species, water availability, maintenance and equitable distribution.",
        "url": "https://www.who.int/health-topics/urban-health",
        "tags": ["urban greening", "trees", "health", "heat"]
    },
    {
        "id": "E-EFF-01", "title": "Energy efficiency in buildings",
        "publisher": "International Energy Agency",
        "summary": "Building efficiency measures can reduce energy demand while maintaining services. Actual savings depend on baseline equipment, usage and local electricity factors.",
        "url": "https://www.iea.org/topics/energy-efficiency",
        "tags": ["efficiency", "cooling", "energy", "emissions"]
    }
]
