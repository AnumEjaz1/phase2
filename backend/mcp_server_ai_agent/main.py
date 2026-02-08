from fastapi import FastAPI, Response
from fastapi.staticfiles import StaticFiles
from .api.endpoints import router as api_router
from .mcp_server.server import server
import asyncio

# Create FastAPI app
app = FastAPI(title="Chat Assistant API", version="1.0.0")

# Serve static files (HTML, CSS, JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include API routes
app.include_router(api_router)

@app.on_event("startup")
async def startup_event():
    """Startup event to initialize the MCP server"""
    print("Starting MCP server...")
    # In a real implementation, we would start the MCP server here
    # await server.run()

@app.get("/")
async def root():
    return {"message": "Chat Assistant API is running"}

@app.get("/chat")
async def chat_ui():
    """Serve the chat interface"""
    from fastapi.responses import FileResponse
    return FileResponse("static/index.html")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "Chat Assistant API"}

@app.get('/favicon.ico', include_in_schema=False)
async def favicon():
    return Response(status_code=204)  # No content

@app.get('/.well-known/appspecific/com.chrome.devtools.json', include_in_schema=False)
async def chrome_devtools_config():
    # Return empty response or a proper configuration if needed
    return Response(status_code=204)  # No content