# correlator/build_graph.py
import json, uuid
from pathlib import Path
from datetime import datetime
import networkx as nx

EVENTS_FN = Path("demo_data/canonical_events.jsonl")
OUT_TIMELINE = Path("demo_data/timeline.ndjson")
OUT_GRAPH_JSON = Path("demo_data/attack_graph.json")

def ts(e):
    return datetime.fromisoformat(e["ts"].replace("Z","+00:00"))

def node_id_for_host(hostname, ip):
    return f"host::{hostname or ip}"

def build():
    G = nx.DiGraph()
    timeline = []

    with EVENTS_FN.open() as f:
        events = [json.loads(line) for line in f]

    events.sort(key=lambda e: ts(e))

    for e in events:
        t = e["ts"]
        ev_id = e.get("id") or str(uuid.uuid4())
        src_n = node_id_for_host(e["src"].get("host"), e["src"].get("ip"))
        dst_n = node_id_for_host(e["dst"].get("host"), e["dst"].get("ip"))

        if not G.has_node(src_n):
            G.add_node(src_n, ip=e["src"].get("ip"), host=e["src"].get("host"), first_seen=t)
            timeline.append({"ts": t, "op":"add_node", "node": src_n, "meta": dict(G.nodes[src_n])})

        if not G.has_node(dst_n):
            G.add_node(dst_n, ip=e["dst"].get("ip"), host=e["dst"].get("host"), first_seen=t)
            timeline.append({"ts": t, "op":"add_node", "node": dst_n, "meta": dict(G.nodes[dst_n])})

        edge_meta = {"action": e["action"], "event_id": ev_id, "ts": t, "raw": e.get("raw"), "ioc": e.get("ioc", {})}

        if not G.has_edge(src_n, dst_n):
            G.add_edge(src_n, dst_n, events=[edge_meta])
            timeline.append({"ts": t, "op":"add_edge", "edge": {"src": src_n, "dst": dst_n}, "meta": edge_meta})
        else:
            G.edges[src_n, dst_n]["events"].append(edge_meta)
            timeline.append({"ts": t, "op":"update_edge", "edge": {"src": src_n, "dst": dst_n}, "meta": edge_meta})

        if e["action"] in ("exec","priv_esc","beacon"):
            timeline.append({"ts": t, "op":"annotate", "target": dst_n, "meta": {"severity":"high","reason": e["action"]}})

    with OUT_TIMELINE.open("w") as f:
        for item in timeline:
            f.write(json.dumps(item) + "\n")

    data = nx.node_link_data(G)
    OUT_GRAPH_JSON.write_text(json.dumps(data, indent=2))
    print("Wrote timeline and graph.")
    print("Timeline entries:", len(timeline))

if __name__ == "__main__":
    build()
