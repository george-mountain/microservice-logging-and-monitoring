from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from prometheus_client import generate_latest, Counter

import os
from routers import items, users
from routers._instrumentation import (
    log_request_failure,
    log_request_start,
    log_request_success,
    log_unprocessable_entity,
    log_validation_error,
    request_log_context,
)
from utils.logger_config import app_logger

app = FastAPI()

os.makedirs("app_logs", exist_ok=True)

request_counter = Counter(
    "http_requests_total",
    "Total number of HTTP requests",
    ["operation", "method", "status"],
)


@app.middleware("http")
async def log_middleware(request: Request, call_next):
    with request_log_context():
        log_request_start(request.method, request.url.path)
        try:
            response = await call_next(request)
            if response.status_code == 422:
                log_unprocessable_entity(request.method, request.url.path)
                request_counter.labels(
                    operation=request.url.path, method=request.method, status="422"
                ).inc()
            else:
                log_request_success(request.method, request.url.path)
                request_counter.labels(
                    operation=request.url.path,
                    method=request.method,
                    status=str(response.status_code),
                ).inc()
        except RequestValidationError as ex:
            log_validation_error(request.method, request.url.path, ex)
            request_counter.labels(
                operation=request.url.path, method=request.method, status="422"
            ).inc()
            response = JSONResponse(
                content={"success": False, "detail": ex.errors()}, status_code=422
            )
        except Exception as ex:
            log_request_failure(request.method, request.url.path, ex)
            request_counter.labels(
                operation=request.url.path, method=request.method, status="500"
            ).inc()
            response = JSONResponse(content={"success": False}, status_code=500)
        finally:
            return response


# Include routers
app.include_router(items.router, prefix="/items", tags=["items"])
app.include_router(users.router, prefix="/users", tags=["users"])


@app.get("/")
def read_root():
    app_logger.info("Root endpoint accessed")
    return {"Hello": "World"}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")
