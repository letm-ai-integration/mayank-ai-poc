from fastmcp import FastMCP

mcp = FastMCP("MyPOCServer")

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

@mcp.tool()
def echo_message(message: str) -> str:
    """Echo back the message provided."""
    return f"Server received: {message}"

@mcp.tool()
def get_python_version() -> str:
    """Get the Python version running the server."""
    import sys
    return f"Python version: {sys.version}"


if __name__ == "__main__":
    print("Server start ho gaya")
    mcp.run()
