from langchain_core.tools import tool
import random

@tool
def random_number_generator(min_val: int, max_val: int) -> str:
    """Generate a random number between min_val and max_val (inclusive). Input format: 'min,max' like '1,100'."""
    try:
        random_num = random.randint(min_val, max_val)
        return f"Random number between {min_val} and {max_val}: {random_num}"
    except Exception as e:
        return f"Error generating random number: {str(e)}"
