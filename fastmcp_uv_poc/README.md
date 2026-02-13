# FastMCP POC with uv

This project is a Proof of Concept (POC) to understand the Model Context Protocol (MCP) using the `FastMCP` framework and `uv` for dependency management.

## Project Structure

- `server.py`: A simple MCP server built with `FastMCP`. It provides tools like `add_numbers` and `echo_message`.
- `client.py`: A Python client that uses the `mcp-python-sdk` to connect to the server over stdio and execute tools.
- `pyproject.toml`: Project configuration and dependencies.

## Prerequisites

- [uv](https://github.com/astral-sh/uv) installed on your system.
- Python 3.12+

## How to Run

### 1. Install Dependencies

```bash
uv sync
```

### 2. Run the Client

The client will automatically start the server as a subprocess and interact with it.

```bash
uv run client.py
```

## How it works

1. **Server**: Uses `@mcp.tool()` decorators to expose Python functions as MCP tools.
2. **Client**: Uses `stdio_client` to launch `uv run server.py`, establishes a session, and calls the tools.
