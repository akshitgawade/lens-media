"""
Vercel ASGI entrypoint for the Narrative Lens backend.

This exists so Vercel's Python runtime can find a top-level `app` object
without changing `main.py`. `main.py` still owns the FastAPI application,
middleware, and routes for local development and Docker.

Do not add Vercel-only business logic here. If you need environment-specific
behavior, put it in `main.py` behind a small env check.
"""
import os
import sys

# Make `backend/` importable so `from main import app` works regardless of the
# working directory Vercel uses when running this entrypoint.
_backend_dir = os.path.dirname(os.path.abspath(__file__))
if _backend_dir not in sys.path:
    sys.path.insert(0, _backend_dir)

from main import app  # noqa: F401
