from fastapi import FastAPI  # pyright: ignore[reportMissingImports]

from app.routes.upload import router as upload_router
from app.routes.analyze import router as analyze_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="Image Analysis Backend Service",
        description="Simulated image upload and analysis API for mobile applications.",
        version="1.0.0",
    )

    @app.get("/", tags=["meta"])
    async def root():
        """
        Simple root endpoint so visiting / in a browser does not return 404.
        """
        return {
            "message": "Image Analysis Backend Service is running.",
            "docs_url": "/docs",
            "openapi_url": "/openapi.json",
        }

    # Register routers
    app.include_router(upload_router, tags=["upload"])
    app.include_router(analyze_router, tags=["analyze"])

    return app


app = create_app()


