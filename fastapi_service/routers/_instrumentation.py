from uuid import uuid4

from utils.logger_config import app_logger


def request_log_context():
    """Create a logging context with a per-request log id."""
    return app_logger.contextualize(log_id=str(uuid4()))


def log_request_start(method: str, path: str) -> None:
    app_logger.info(f"Request to access {method} {path}")


def log_request_success(method: str, path: str) -> None:
    app_logger.info(f"Request to {method} {path} successful")


def log_unprocessable_entity(method: str, path: str) -> None:
    app_logger.error(f"Unprocessable Entity: {method} {path}")


def log_validation_error(method: str, path: str, ex: Exception) -> None:
    app_logger.error(f"Validation error for request to {method} {path}: {ex}")


def log_request_failure(method: str, path: str, ex: Exception) -> None:
    app_logger.error(f"Request to {method} {path} failed: {ex}")
