import networkx as nx
from app.data import LOCATIONS, INTERVENTIONS, EVIDENCE

def build_graph():
    graph = nx.DiGraph()
    graph.add_node("Extreme heat", kind="EnvironmentalRisk")
    graph.add_node("Cooling demand", kind="WelfarePressure")
    graph.add_edge("Extreme heat", "Cooling demand", relation="INCREASES")
    graph.add_node("Energy affordability", kind="WelfareConcern")
    graph.add_edge("Cooling demand", "Energy affordability", relation="CAN_WORSEN")
    for loc in LOCATIONS:
        graph.add_node(loc["id"], label=loc["name"], kind="Location")
        graph.add_edge(loc["id"], "Extreme heat", relation="EXPOSED_TO")
    for item in INTERVENTIONS:
        graph.add_node(item["id"], label=item["name"], kind="Intervention")
        graph.add_edge("Extreme heat", item["id"], relation="MITIGATED_BY")
        evidence = item["evidence"]
        graph.add_node(evidence, kind="Evidence")
        graph.add_edge(item["id"], evidence, relation="SUPPORTED_BY")
    return graph

def graph_payload():
    g = build_graph()
    nodes = [{"id": n, **attrs} for n, attrs in g.nodes(data=True)]
    edges = [{"source": u, "target": v, **attrs} for u, v, attrs in g.edges(data=True)]
    return {"nodes": nodes, "edges": edges, "note": "Illustrative starter ontology; evidence links require expert review."}
