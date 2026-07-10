from prometheus_client import Counter

# Prometheus counter for request metrics
request_counter = Counter(
    "requests_total", "Total number of requests", ["endpoint", "method", "status"]
)


def record_request(endpoint, method, status):
    request_counter.labels(endpoint=endpoint, method=method, status=status).inc()


def log_request(logger, message, endpoint, method, status):
    if status in {"error", "not_found"}:
        logger.error(message)
    else:
        logger.info(message)
    record_request(endpoint, method, status)


def log_and_record_request(logger, message, endpoint, method, status):
    log_request(logger, message, endpoint, method, status)
