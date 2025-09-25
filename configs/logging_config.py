import logging
import os

def setup_logging(default_level=logging.INFO):
    """Setup basic logging"""
    logging.basicConfig(level=default_level,
                        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                        datefmt='%Y-%m-%d %H:%M:%S')