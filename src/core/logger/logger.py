import logging
import os
from logging.handlers import RotatingFileHandler


def _ensure_logs_dir():
    logs_dir = "logs"
    if not os.path.exists(logs_dir):
        os.makedirs(logs_dir)
    return logs_dir


def _build_logger():
    logs_dir = _ensure_logs_dir()
    log_file = os.path.join(logs_dir, "app.log")

    app_logger = logging.getLogger("car_rental_app")

    if app_logger.handlers:
        return app_logger

    app_logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler = RotatingFileHandler(
        log_file,
        maxBytes=1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    app_logger.addHandler(file_handler)
    app_logger.addHandler(console_handler)

    app_logger.propagate = False

    return app_logger


logger = _build_logger()