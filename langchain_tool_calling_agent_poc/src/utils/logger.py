"""Logging utilities"""
import logging
from config.settings import settings

def setup_logger(name: str):
    """Setup and return logger instance"""
    logger = logging.getLogger(name)
    logger.setLevel(settings.LOG_LEVEL)
    
    handler = logging.StreamHandler()
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)
    
    return logger
