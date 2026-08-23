from src.config.setting import LOG_FILE, LOG_LEVEL
import logging


def setup_logging():
    logging.basicConfig(
        level=LOG_LEVEL,
        filename=LOG_FILE,
        encoding="utf-8",
        filemode="a",
        format="{asctime} - {levelname} - {name} - {message}",
        style="{",
        datefmt="%Y-%m-%d %H:%M",
    )
