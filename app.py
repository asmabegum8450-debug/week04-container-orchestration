import os
import socket
import time
from flask import Flask, jsonify
app = Flask(__name__)
started = time.monotonic()
@app.get('/')
def home():
    return f'<h1>Container Orchestration Demo</h1><p>Hostname: {socket.gethostname()}</p><p>Uptime: {int(time.monotonic()-started)} seconds</p><a href="/healthz">Health check</a> | <a href="/metadata">Runtime metadata</a>'
@app.get('/healthz')
def health():
    return jsonify(status='healthy')
@app.get('/metadata')
def metadata():
    return jsonify(hostname=socket.gethostname(), uptime=int(time.monotonic()-started), uid=os.getuid())
