import logging
from pathlib import Path


def get_logger(name: str = "car_rental_app") -> logging.Logger:
    logger_instance = logging.getLogger(name)

    if logger_instance.handlers:
        return logger_instance

    logger_instance.setLevel(logging.INFO)

    project_root = Path(__file__).resolve().parents[3]
    logs_dir = project_root / "logs"
    logs_dir.mkdir(exist_ok=True)

    log_file = logs_dir / "app.log"

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)

    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(logging.INFO)
    stream_handler.setFormatter(formatter)

    logger_instance.addHandler(file_handler)
    logger_instance.addHandler(stream_handler)

    return logger_instance


logger = get_logger("car_rental_app")