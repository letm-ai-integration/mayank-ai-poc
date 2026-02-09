from langchain_core.tools import tool

@tool
def text_length_counter(text: str) -> str:
    """Count the number of characters and words in the given text."""
    char_count = len(text)
    word_count = len(text.split())
    return f"Text analysis - Characters: {char_count}, Words: {word_count}"
