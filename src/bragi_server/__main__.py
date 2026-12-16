import logging
import os

from waitress import serve

from bragi_server.app import create_app


DEFAULT_WAITRESS_THREADS = 32


def _read_threads() -> int:
    value = os.environ.get("WAITRESS_THREADS", str(DEFAULT_WAITRESS_THREADS)).strip()
    try:
        threads = int(value)
    except ValueError:
        threads = 0
    if threads < 1:
        raise ValueError("WAITRESS_THREADS must be a positive integer.")
    return threads


def main() -> None:
    threads = _read_threads()
    logging.getLogger("waitress").info(
        "Starting Waitress on port 8000 with %d worker threads.", threads
    )
    serve(create_app(), host="0.0.0.0", port=8000, threads=threads)


if __name__ == "__main__":
    main()
