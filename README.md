# StackPanel Python Deploy Test

Minimal Flask + Gunicorn test app for verifying StackPanel Git Deploy.

- Works with `flask-gunicorn` (`wsgi:app`), `gunicorn-app` (`app:app`), and `python-app` (`python app.py`).
- Endpoints: `/` (HTML status page) and `/health` (JSON health check).
