"""WSGI entry point for production servers (gunicorn)."""

from busylight import app, init_app

init_app()
