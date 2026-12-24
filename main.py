from fastmcp import FastMCP
from src.tools.registry import register_tools
from src.dependencies.container import container
from dishka_fastmcp import setup_dishka

mcp = FastMCP("openweather mcp")
register_tools(mcp)
setup_dishka(container=container, app=mcp)


if __name__ == "__main__":
    mcp.run()