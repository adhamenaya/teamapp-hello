"""Minimal Flask application used to test the team app hosting pipeline.

The app holds no state and needs no database, so it can run beside the main
team app without sharing anything with it except the tunnel network.
"""

import os

from flask import Flask, jsonify

app = Flask(__name__)

# The release label is injected at image build time (see Dockerfile), so the
# page shows which image the NAS is actually running after an update.
APP_VERSION = os.environ.get("APP_VERSION", "dev")


@app.get("/")
def index():
    """Return a plain greeting with the running release label."""
    return f"Hello, world! (teamapp-hello {APP_VERSION})\n", 200, {
        "Content-Type": "text/plain; charset=utf-8"
    }


@app.get("/health")
def health():
    """Return a small JSON payload for liveness checks."""
    return jsonify(status="ok", version=APP_VERSION)


if __name__ == "__main__":
    # Development entry point only. The container serves through gunicorn.
    app.run(host="127.0.0.1", port=8000)
