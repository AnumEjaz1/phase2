from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api.auth_router import router as auth_router
from .api.todo_router import router as todo_router
from .api.user_router import router as user_router
from .database import create_db_and_tables
import os


def create_app():
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="Todo API",
        description="API for Todo Full-Stack Web Application with JWT Authentication",
        version="1.0.0"
    )

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # In production, replace with specific origins
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Create database tables on startup
    @app.on_event("startup")
    def on_startup():
        create_db_and_tables()

    # Include routers
    app.include_router(auth_router, prefix="/api")
    app.include_router(todo_router, prefix="/api/users")
    app.include_router(user_router, prefix="/api")

    # Health check endpoint
    @app.get("/health")
    def health_check():
        return {"status": "healthy"}

    # Root endpoint
    @app.get("/")
    def read_root():
        return {"message": "Welcome to the Todo API"}

    return app


# Create the application instance
app = create_app()


# Main entry point for running the application directly
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", "8000")),
        reload=True
    )