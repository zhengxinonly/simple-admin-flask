import logging
from pathlib import Path

from loguru import logger


class InterceptHandler(logging.Handler):
    def emit(self, record):
        logger_opt = logger.opt(depth=6, exception=record.exc_info)
        logger_opt.log(record.levelno, record.getMessage())


def register_loguru(app):
    log_file = Path(app.config["LOGFILE"])
    log_file.parent.mkdir(parents=True, exist_ok=True)
    logger.add(
        log_file,
        level=app.config["LOG_LEVEL"],
        format="{time} {level} {message}",
        backtrace=app.config["LOG_BACKTRACE"],
        rotation="25 MB",
    )
    app.logger.addHandler(InterceptHandler())
