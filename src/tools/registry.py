from fastmcp import FastMCP
from src.tools import user, openweather

def register_tools(mcp: FastMCP) -> None:
    user.register_tools(mcp)
    openweather.register_tools(mcp)
