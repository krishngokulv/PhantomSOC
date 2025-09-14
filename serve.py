# serve.py
from flask import Flask, send_from_directory, jsonify
from pathlib import Path
import json

app = Flask(__name__, static_folder="web")

TIMELINE_FN = Path("demo_data/timeline.ndjson")

@app.route("/api/timeline")
def timeline():
    items = []
    with TIMELINE_FN.open() as f:
        for line in f:
            if line.strip():
                items.append(json.loads(line))
    return jsonify(items)

@app.route("/", defaults={"path": ""})
@app.route("/<path:path>")
def static_proxy(path):
    if path == "" or path == "/":
        return send_from_directory("web", "index.html")
    return send_from_directory("web", path)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
