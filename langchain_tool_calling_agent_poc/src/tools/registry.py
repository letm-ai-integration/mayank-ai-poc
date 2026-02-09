from src.tools.calculator import calculator
from src.tools.time_tool import get_current_time
from src.tools.random_tool import random_number_generator
from src.tools.text_tool import text_length_counter
from src.tools.weather_tool import get_weather
from src.tools.wikipedia_tool import wikipedia_search

TOOLS_REGISTRY = {
    "calculator": calculator,
    "get_current_time": get_current_time,
    "random_number_generator": random_number_generator,
    "text_length_counter": text_length_counter,
    "get_weather": get_weather,
    "wikipedia_search": wikipedia_search,
}

def get_all_tools():
    """Get all registered tools"""
    return TOOLS_REGISTRY

def get_tool(tool_name: str):
    """Get specific tool by name"""
    return TOOLS_REGISTRY.get(tool_name)

def get_tools_list():
    """Get list of tool objects for LangChain agent"""
    return list(TOOLS_REGISTRY.values())
