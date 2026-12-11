import sys

try:
    from .manage import app, config_name, start_scheduler
except SystemExit:
    # Gunicorn halts on WORKER_BOOT_ERROR (3) instead of respawning a worker that cannot start
    sys.exit(3)

start_scheduler(config_name)
