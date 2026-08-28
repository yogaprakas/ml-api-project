import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

logs_dir = Path("logs")
logs_dir.mkdir(parents=True, exist_ok=True)  # <-- this creates the folder if missin


def setup_logging():
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)

    logger = logging.getLogger("ml_api")
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers if the app reloads
    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # Rotating file handler
    file_handler = RotatingFileHandler(
        logs_dir / "app.log",
        maxBytes=5 * 1024 * 1024,
        backupCount=3
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger