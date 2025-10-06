from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from mock_mcp_db import mcp as docs_mcp
from mock_mcp_email import mcp as email_mcp
from hypercorn.asyncio import serve
from hypercorn.config import Config
from contextlib import asynccontextmanager
import asyncio

# Create MCP HTTP apps
docs_app = docs_mcp.http_app()
email_app = email_mcp.http_app()

# Combine lifespans for both MCP apps
@asynccontextmanager
async def combined_lifespan(app: FastAPI):
    # Start both MCP app lifespans
    async with docs_app.lifespan(app), email_app.lifespan(app):
        yield

# Main FastAPI app with combined lifespan
app = FastAPI(lifespan=combined_lifespan)

# Allow CORS (optional)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Mount the MCP apps under their respective paths
app.mount("/docs", docs_app)
app.mount("/email", email_app)

async def main():
    config = Config()
    config.bind = ["127.0.0.1:10000"]  # use the port in your config
    await serve(app, config)

if __name__ == "__main__":
    asyncio.run(main())