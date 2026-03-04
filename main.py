import sys
from contextlib import asynccontextmanager
from dotenv import load_dotenv

# Load environment variables before other imports
load_dotenv()

from fastapi import FastAPI, HTTPException
from fastmcp import FastMCP
from fastmcp.utilities.lifespan import combine_lifespans
import uvicorn

from src.config import settings
from src.models import AddRequest, AddResponse
from src.services import CalculatorService
from src.mcp import register_tools


# Create FastMCP instance
mcp = FastMCP(name="Calculator MCP Server")

# Register MCP tools
register_tools(mcp)

# Create MCP streamable HTTP app
mcp_http_app = mcp.http_app(transport="streamable-http", path="/")


# Define FastAPI lifespan
@asynccontextmanager
async def app_lifespan(app):
    """FastAPI application lifespan."""
    # Startup
    yield
    # Shutdown


# Create FastAPI application with combined lifespans
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=combine_lifespans(app_lifespan, mcp_http_app.lifespan),
)


# Mount MCP streamable HTTP transport
app.mount("/mcp", mcp_http_app)


# REST API endpoints
@app.post("/api/v1/calculate/add", response_model=AddResponse)
async def add_numbers(request: AddRequest) -> AddResponse:
    """Add a list of numbers together via REST API."""
    try:
        result = CalculatorService.add(request.numbers)
        return AddResponse(result=result, count=len(request.numbers))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    # Check for stdio mode
    if "--stdio" in sys.argv:
        # Run MCP in stdio mode (for CLI/subprocess usage)
        mcp.run()
    else:
        # Run HTTP server (default mode)
        uvicorn.run(
            app,
            host=settings.HOST,
            port=settings.PORT,
            log_level=settings.LOG_LEVEL,
        )
