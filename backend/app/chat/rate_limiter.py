import time
import logging
from collections import deque
from typing import Dict
from fastapi import HTTPException, status

logger = logging.getLogger(__name__)

class UserRateLimiter:
    """In-memory rate limiter enforcing maximum requests per minute window per authenticated user."""

    def __init__(self, max_requests: int = 30, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._user_requests: Dict[str, deque] = {}

    def check_rate_limit(self, user_id: str) -> None:
        """
        Enforces sliding-window rate limit for given user ID.

        Raises:
            HTTPException (429): If request count exceeds max_requests within window_seconds.
        """
        now = time.time()
        if user_id not in self._user_requests:
            self._user_requests[user_id] = deque()

        timestamps = self._user_requests[user_id]

        # Evict outdated request timestamps older than window_seconds
        while timestamps and timestamps[0] <= now - self.window_seconds:
            timestamps.popleft()

        if len(timestamps) >= self.max_requests:
            logger.warning(f"Rate limit exceeded for user '{user_id}': {len(timestamps)} requests in last {self.window_seconds}s.")
            raise HTTPException(
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                detail=f"Rate limit exceeded. Maximum {self.max_requests} requests per minute allowed."
            )

        timestamps.append(now)

# Global singleton rate limiter instance (30 req / min)
global_rate_limiter = UserRateLimiter(max_requests=30, window_seconds=60)
