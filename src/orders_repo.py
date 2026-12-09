import os
import socket


def ping_db() -> bool:
    host = os.environ.get("PGHOST", "localhost")
    port = int(os.environ.get("PGPORT", "5432"))
    with socket.create_connection((host, port), timeout=1.0):
        return True
