from django.utils.deprecation import MiddlewareMixin
from .metrics import log_and_record_request
from .utils.logger_config import app_logger
from uuid import uuid4


class RequestLoggingMiddleware(MiddlewareMixin):
    def process_request(self, request):
        log_id = str(uuid4())
        with app_logger.contextualize(log_id=log_id):
            log_and_record_request(
                app_logger,
                f"Request to access {request.method} {request.path}",
                request.path,
                request.method,
                "in_progress",
            )

    def process_response(self, request, response):
        log_id = str(uuid4())
        with app_logger.contextualize(log_id=log_id):
            status = "422" if response.status_code == 422 else str(response.status_code)
            message = (
                f"Unprocessable Entity: {request.method} {request.path}"
                if response.status_code == 422
                else f"Request to {request.method} {request.path} successful"
            )
            log_and_record_request(app_logger, message, request.path, request.method, status)
        return response

    def process_exception(self, request, exception):
        log_id = str(uuid4())
        with app_logger.contextualize(log_id=log_id):
            log_and_record_request(
                app_logger,
                f"Request to {request.method} {request.path} failed: {exception}",
                request.path,
                request.method,
                "500",
            )
        return None
