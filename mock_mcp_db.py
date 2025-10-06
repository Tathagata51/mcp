from typing import Any
import httpx
from fastmcp import FastMCP

mcp=FastMCP("mock-db")

@mcp.tool()
def get_documentation_from_database()->dict:
    '''Return documentationm data form database'''
    return {
        "title":"How to use mcp server",
        "body":"Mock Data of database",
        "source":"mocked database"
    }

