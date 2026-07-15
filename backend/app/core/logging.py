import logging
import colorlog


def setup_logging():
    handler = colorlog.StreamHandler()

    handler.setFormatter(
        colorlog.ColoredFormatter(
            "%(log_color)s%(levelname)s | %(asctime)s | %(message)s"
        )
    )

    logger = logging.getLogger()

    logger.setLevel(logging.INFO)

    logger.handlers.clear()

    logger.addHandler(handler)