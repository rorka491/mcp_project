from fastmcp import FastMCP
from src.tools import user

def register_tools(mcp: FastMCP) -> None:
    user.register_tools(mcp)