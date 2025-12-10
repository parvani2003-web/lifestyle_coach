"""
Logging utilities.
"""

import logging
from datetime import datetime


def setup_logger(name: str, level=logging.INFO) -> logging.Logger:
    """Set up a logger with consistent formatting."""
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    
    return logger


def log_node_entry(logger: logging.Logger, node_name: str, state_keys: list = None):
    """Log entry into a graph node."""
    msg = f"🔵 Entering node: {node_name}"
    if state_keys:
        msg += f" | State keys: {', '.join(state_keys)}"
    logger.info(msg)


def log_node_exit(logger: logging.Logger, node_name: str, updates: dict = None):
    """Log exit from a graph node."""
    msg = f"🟢 Exiting node: {node_name}"
    if updates:
        msg += f" | Updates: {', '.join(updates.keys())}"
    logger.info(msg)


def log_error(logger: logging.Logger, node_name: str, error: Exception):
    """Log an error in a graph node."""
    logger.error(f"🔴 Error in {node_name}: {str(error)}", exc_info=True)
