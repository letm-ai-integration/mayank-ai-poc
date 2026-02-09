from langchain_core.tools import tool
import datetime

@tool
def get_current_time() -> str:
    """Use this tool to get the current date and time."""
    now = datetime.datetime.now()
    return f"Current date and time: {now.strftime('%Y-%m-%d %H:%M:%S')}"
