"""HunarSetu entry point: Flask app, served by waitress on 127.0.0.1, opens the browser."""
import socket
import threading
import webbrowser

from flask import Flask, jsonify, send_from_directory
from waitress import serve

import catalog
import db
import seed
from config import resource_path

app = Flask(__name__, static_folder=None)


@app.get("/")
def index():
    return send_from_directory(resource_path("static"), "index.html")


@app.get("/static/<path:name>")
def static_files(name):
    return send_from_directory(resource_path("static"), name)


@app.get("/api/config")
def api_config():
    return jsonify({
        "skills": [{k: s[k] for k in ("id", "label_en", "label_hi", "category", "risk")} for s in catalog.SKILLS.values()],
        "localities": list(catalog.LOCALITIES.values()),
        "slots": [{"id": k, "label": v} for k, v in catalog.SLOTS.items()],
        "levels": list(catalog.LEVELS),
        "languages": [{"id": k, "label": v} for k, v in catalog.LANGUAGES.items()],
        "impact_status": "Estimate, based on " + catalog.IMPACT["status"],
    })


@app.post("/api/demo/reset")
def demo_reset():
    with db.connect() as conn:
        seed.reset(conn)
    return jsonify({"status": "reset"})


@app.get("/api/health")
def health():
    return jsonify({"status": "ok"})


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def setup_database():
    with db.connect() as conn:
        db.init_db(conn)
        seed.seed_if_empty(conn)


def main():
    setup_database()
    port = free_port()
    url = f"http://127.0.0.1:{port}/"
    print(f"HunarSetu is running at {url}", flush=True)
    print("Close this window to stop the app.", flush=True)
    threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    serve(app, host="127.0.0.1", port=port)


if __name__ == "__main__":
    main()
