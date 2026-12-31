import os
import platform
import socket
from datetime import datetime, timezone
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    py_ver = platform.python_version()
    host = socket.gethostname()
    port = os.environ.get("PORT", "8000")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>StackPanel Python Deploy Test</title>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      min-height: 100vh;
      display: grid;
      place-items: center;
      background: #09090b;
      color: #ededed;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      padding: 24px;
    }}
    .card {{
      width: 100%;
      max-width: 520px;
      background: #111318;
      border: 1px solid rgba(255,255,255,0.12);
      border-radius: 16px;
      padding: 28px;
      box-shadow: 0 20px 50px rgba(0,0,0,0.45);
    }}
    .badge {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 5px 12px;
      border-radius: 999px;
      background: rgba(16,185,129,0.14);
      color: #34d399;
      font-size: 12px;
      font-weight: 700;
      margin-bottom: 16px;
    }}
    .dot {{
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #10b981;
    }}
    h1 {{ font-size: 24px; font-weight: 800; letter-spacing: -0.02em; margin-bottom: 8px; }}
    p {{ color: #a1a1aa; font-size: 14px; line-height: 1.5; margin-bottom: 20px; }}
    .meta {{
      display: grid;
      gap: 10px;
      background: #09090b;
      border: 1px solid rgba(255,255,255,0.08);
      border-radius: 12px;
      padding: 14px 16px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 12.5px;
    }}
    .row {{ display: flex; justify-content: space-between; gap: 12px; }}
    .k {{ color: #71717a; }}
    .v {{ color: #e4e4e7; font-weight: 600; }}
  </style>
</head>
<body>
  <div class="card">
    <div class="badge"><span class="dot"></span> Python Deployment Live</div>
    <h1>StackPanel Python Test App</h1>
    <p>Your Python Flask + Gunicorn deployment is running cleanly behind StackPanel &amp; JetGate.</p>
    <div class="meta">
      <div class="row"><span class="k">Runtime</span><span class="v">Python {py_ver} (Flask + Gunicorn)</span></div>
      <div class="row"><span class="k">Port</span><span class="v">{port}</span></div>
      <div class="row"><span class="k">Server</span><span class="v">{host}</span></div>
      <div class="row"><span class="k">Time</span><span class="v">{now}</span></div>
      <div class="row"><span class="k">Health Check</span><span class="v">/health</span></div>
    </div>
  </div>
</body>
</html>"""


@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "runtime": f"python-{platform.python_version()}",
        "port": os.environ.get("PORT", "8000"),
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="127.0.0.1", port=port)
