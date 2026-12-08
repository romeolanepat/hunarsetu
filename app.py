"""HunarSetu entry point: Flask app, served by waitress on 127.0.0.1, opens the browser."""
import socket
import threading
import webbrowser

from flask import Flask, jsonify, send_from_directory
from waitress import serve

from config import resource_path

app = Flask(__name__, static_folder=None)


@app.get("/")
def index():
    return send_from_directory(resource_path("static"), "index.html")


@app.get("/static/<path:name>")
def static_files(name):
    return send_from_directory(resource_path("static"), name)


@app.get("/api/health")
def health():
    return jsonify({"status": "ok"})


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def main():
    port = free_port()
    url = f"http://127.0.0.1:{port}/"
    print(f"HunarSetu is running at {url}", flush=True)
    print("Close this window to stop the app.", flush=True)
    threading.Timer(0.8, lambda: webbrowser.open(url)).start()
    serve(app, host="127.0.0.1", port=port)


if __name__ == "__main__":
    main()
