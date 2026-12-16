# Gunicorn configuration for busylight.
# One worker only: the LED strip, blink thread and disco thread live in
# this process, and two processes must not drive the same GPIO pins.

bind = "0.0.0.0:5000"
workers = 1
threads = 4
worker_class = "gthread"
timeout = 30
graceful_timeout = 10
max_requests = 0
accesslog = "-"
errorlog = "-"
loglevel = "info"
