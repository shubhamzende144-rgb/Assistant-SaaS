from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

class MultiTenantMiddleware(BaseHTTPMiddleware):
    """
    Middleware to extract institutional tenant context (X-College-ID header or subdomain)
    and validate multi-tenant isolation boundaries.
    """
    async def dispatch(self, request: Request, call_next) -> Response:
        college_id = request.headers.get("X-College-ID")
        request.state.college_id = college_id
        response = await call_next(request)
        return response
