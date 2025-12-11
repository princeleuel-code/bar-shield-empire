"""Health-check routes for the Bar Shield backend."""

from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/", summary="Health check")
def health_check() -> dict[str, str]:
    """Return a simple status payload indicating the service is running.

    Returns:
        dict[str, str]: Payload containing service status and description.
    """

    return {"status": "ok", "message": "Bar Shield backend is healthy"}
