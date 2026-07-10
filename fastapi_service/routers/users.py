from fastapi import APIRouter, HTTPException, Request
from prometheus_client import Counter
from pydantic import BaseModel
from typing import List
from routers._instrumentation import request_log_context

router = APIRouter()

request_counter = Counter(
    "user_requests_total", "Total number of user requests", ["operation", "status"]
)


class User(BaseModel):
    user_id: int
    username: str


@router.get("/", response_model=List[User])
async def read_users(request: Request):
    """
    Retrieve a list of users.

    Returns:
        List[User]: A list of users.
    """
    with request_log_context():
        try:
            return [
                {"user_id": 1, "username": "User One"},
                {"user_id": 2, "username": "User Two"},
            ]
        except Exception:
            request_counter.labels(operation="read", status="error").inc()
            raise HTTPException(status_code=500, detail="Failed to retrieve users")


@router.post("/", response_model=User)
async def create_user(request: Request, user: User):
    """
    Create a new user.

    Args:
        user (User): The user to create.

    Returns:
        User: The created user.
    """
    with request_log_context():
        try:
            return {"user_id": 3, "username": user.username}
        except Exception:
            request_counter.labels(operation="create", status="error").inc()
            raise HTTPException(status_code=500, detail="Failed to create user")
