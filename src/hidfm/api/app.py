"""FastAPI application factory."""

from fastapi import FastAPI
from hidfm.api.routes import health, data as data_routes


def create_app() -> FastAPI:
    """
    Create and configure the FastAPI application.

    Returns:
        Configured FastAPI instance
    """
    app = FastAPI(
        title="HIDFM API",
        description="Hierarchical Interactive Data and Geospatial Framework API",
        version="0.1.0",
    )

    # Include routers
    app.include_router(health.router, prefix="/api/v1", tags=["health"])
    app.include_router(data_routes.router, prefix="/api/v1", tags=["data"])

    return app
