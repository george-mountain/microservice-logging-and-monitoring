from django.utils.deprecation import MiddlewareMixin
from uuid import uuid4

from .utils.logger_config import app_logger


class RequestLoggingMiddleware(MiddlewareMixin):
    def process_request(self, request):
        log_id = str(uuid4())
        with app_logger.contextualize(log_id=log_id):
            app_logger.info(f"Request to access {request.method} {request.path}")

    def process_response(self, request, response):
        log_id = str(uuid4())
        with app_logger.contextualize(log_id=log_id):
            if response.status_code == 422:
                app_logger.error(
                    f"Unprocessable Entity: {request.method} {request.path}"
                )
            else:
                app_logger.info(
                    f"Request to {request.method} {request.path} completed with {response.status_code}"
                )
        return response

    def process_exception(self, request, exception):
        log_id = str(uuid4())
        with app_logger.contextualize(log_id=log_id):
            app_logger.error(
                f"Request to {request.method} {request.path} failed: {exception}"
            )
        return None
