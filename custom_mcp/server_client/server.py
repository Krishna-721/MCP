from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Demo MCP Server")


@mcp.tool()
def add_two_nums(a: int, b: int) -> int:
    return a + b


if __name__ == "__main__":
    mcp.run()