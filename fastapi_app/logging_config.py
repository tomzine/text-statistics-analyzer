import logging

def configure_logging():
    logger = logging.getLogger("school_api")
    logger.setLevel(logging.DEBUG)

    logger.propagate = False

    if not logger.handlers:

        handler = logging.StreamHandler()
        handler.setLevel(logging.DEBUG)

        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

        handler.setFormatter(formatter)

        logger.addHandler(handler)