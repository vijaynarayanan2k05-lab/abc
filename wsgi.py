from app import app

# Expose the WSGI callable for use by WSGI servers (gunicorn, etc.)
# Example: gunicorn wsgi:app -w 4 -b 0.0.0.0:5000
