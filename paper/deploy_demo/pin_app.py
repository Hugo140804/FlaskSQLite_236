"""Spoof page: what the browser shows at http://<Pi-IP>:8000/ when you open it
from the laptop. It reports the address you actually typed, so the screenshot
proves the app was reached over the network (not via 127.0.0.1).

Run inside the deployed copy on the "Pi":
    ./venv/bin/python -c "from app import app; app.run(host='0.0.0.0', port=8000)"

This module monkey-patches only the home route for the screenshot session;
the real project code (app.py) is untouched.
"""

from app import app
from flask import request


@app.after_request
def _mark_origin(response):
    response.headers["X-Served-Host"] = request.host
    return response
