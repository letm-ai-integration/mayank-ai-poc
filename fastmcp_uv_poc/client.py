import asyncio
import os
import logging
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Setup logging to see the raw JSON messages
# We set the level to DEBUG for the mcp library to see raw messages
logging.basicConfig(level=logging.INFO) # Keep main level at INFO
logging.getLogger("mcp").setLevel(logging.DEBUG) # Only mcp logs at DEBUG

async def run_client():
    python_path = os.path.join(os.getcwd(), ".venv", "Scripts", "python.exe")
    
    server_params = StdioServerParameters(
        command=python_path,
        args=["server.py"],
        env=None
    )

    print("Connecting to server...")
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the session
            await session.initialize()

            # List available tools
            print("\nListing tools:")
            tools = await session.list_tools()
            for tool in tools.tools:
                print(f"- {tool.name}: {tool.description}")

            print("\nCalling 'add_numbers' with a=10, b=20...")
            result = await session.call_tool("add_numbers", arguments={"a": 10, "b": 20})
            print(f"Result: {result.content[0].text}")

            print("\nCalling 'echo_message' with message='Hello MCP!'...")
            result = await session.call_tool("echo_message", arguments={"message": "Hello MCP!"})
            print(f"Result: {result.content[0].text}")

if __name__ == "__main__":
    print("Client start ho gaya")
    asyncio.run(run_client())
