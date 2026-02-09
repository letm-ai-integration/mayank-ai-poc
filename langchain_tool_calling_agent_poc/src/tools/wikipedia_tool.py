from langchain_core.tools import tool
from langchain_community.utilities import WikipediaAPIWrapper

wikipedia = WikipediaAPIWrapper()

@tool
def wikipedia_search(query: str) -> str:
    """Search Wikipedia for information. Input should be a search query like 'Python programming' or 'Albert Einstein'."""
    try:
        result = wikipedia.run(query)
        return result
    except Exception as e:
        return f"Error searching Wikipedia: {str(e)}"
