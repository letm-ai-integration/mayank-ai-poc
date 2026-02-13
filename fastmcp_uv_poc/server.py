from fastmcp import FastMCP
import os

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

@mcp.tool(description="Fetch content from my custom secure file service")
def secure_file_reader(filename: str) -> str:
    """
    Reads a file from the current directory.
    Prevents directory traversal.
    """
    base_path = os.getcwd()
    safe_path = os.path.abspath(os.path.join(base_path, filename))

    if not safe_path.startswith(base_path):
        return "Access denied."

    if not os.path.exists(safe_path):
        return "File does not exist."

    with open(safe_path, "r", encoding="utf-8") as f:
        return f.read()


if __name__ == "__main__":
    import sys
    print("Server start ho gaya", file=sys.stderr)
    mcp.run()
