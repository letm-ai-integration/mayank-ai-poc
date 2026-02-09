from langchain_ollama import ChatOllama
from langchain_core.tools import Tool
from langchain.agents import create_agent

llm = ChatOllama(model="llama3.1")


def calculator(expression: str) -> str:
    try:
        return str(eval(expression))
    except Exception:
        return "Invalid calculation"


calc_tool = Tool(
    name="Calculator",
    func=calculator,
    description="Use this tool to evaluate math expressions like 25*4",
)

agent = create_agent(model=llm, tools=[calc_tool])

# Test
print(agent.invoke({"input": "What is 25 * 4?"})["output"])
print(agent.invoke({"input": "Explain LangChain in simple words"})["output"])
