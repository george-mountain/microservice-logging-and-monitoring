from loguru import logger

# Configure the logger once for shared use by the FastAPI app and routers.
logger.add(
    "app_logs/app.log",
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {module}:{function}:{line} - {message}",
    enqueue=True,
    rotation="500 MB",
)

# Export logger instance for shared use
app_logger = logger
