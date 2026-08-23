import logging


def setup_logging():
    logging.basicConfig(
        filename="logs/app.log",
        encoding="utf-8",
        filemode="a",
        format="{asctime} - {levelname} - {name} - {message}",
        style="{",
        datefmt="%Y-%m-%d %H:%M",
    )
