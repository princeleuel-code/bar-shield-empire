"""Application factory for the Bar Shield backend."""

from fastapi import FastAPI

from barshield.routes.health import router as health_router


def create_app() -> FastAPI:
    """Create and configure the FastAPI application.

    Returns:
        FastAPI: Configured FastAPI application with health-check routes.
    """

    app = FastAPI(title="Bar Shield Backend", version="0.1.0")
    app.include_router(health_router)
    return app


app = create_app()
