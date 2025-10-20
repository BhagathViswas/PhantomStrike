from logging import getLogger, StreamHandler, Formatter, INFO
import os
def get_logger(name):
    logger = getLogger(name)
    if not logger.handlers:
        h = StreamHandler()
        h.setFormatter(Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
        logger.addHandler(h)
    logger.setLevel(INFO if os.getenv("LOG_LEVEL","INFO")=="INFO" else os.getenv("LOG_LEVEL","DEBUG"))
    return logger
