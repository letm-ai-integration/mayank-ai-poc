from langchain_core.tools import tool

@tool
def calculator(expression: str) -> str:
    """Use this tool to perform mathematical calculations. Input should be a valid math expression like '25*4+10'."""  
    try:
        result = eval(expression)
        return f"The result is: {result}"
    except Exception as e:
        return f"Error in calculation: {str(e)}"
