# Minimal Flask app

This repository contains a minimal Flask application intended for local development and containerized deployment.

Files created:

- `app.py` - the Flask application and local run entry
- `wsgi.py` - WSGI entrypoint used by Gunicorn
- `requirements.txt` - Python requirements
- `Dockerfile` - container image build
- `.dockerignore` - files to exclude from the image
- `tests/test_app.py` - simple pytest tests

Run locally (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate
pip install -r requirements.txt
python app.py    # runs development server on http://127.0.0.1:5000
# or use gunicorn for a production-like server:
gunicorn wsgi:app -w 4 -b 0.0.0.0:5000
# run tests
pytest -q
```

Build and run with Docker (PowerShell):

```powershell
docker build -t minimal-flask-app:latest .
docker run -p 5000:5000 minimal-flask-app:latest
```

Notes:
- The Docker image uses Gunicorn as the production WSGI server.
- Adjust number of workers in the Dockerfile `CMD` as appropriate for your CPU.
