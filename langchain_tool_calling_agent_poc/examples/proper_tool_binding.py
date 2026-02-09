"""Proper way to specify tools in LangChain"""
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate

# Define tools
@tool
def calculator(expression: str) -> str:
    """Perform mathematical calculations"""
    return str(eval(expression))

@tool
def get_time() -> str:
    """Get current time"""
    import datetime
    return datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

# METHOD 1: bind_tools() - Direct tool binding
llm = ChatOllama(model="llama3.1:latest")
llm_with_tools = llm.bind_tools([calculator, get_time])

# METHOD 2: create_tool_calling_agent - Agent with tools
tools = [calculator, get_time]

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant with access to tools."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# Usage
if __name__ == "__main__":
    # Method 1
    result = llm_with_tools.invoke("What is 25 * 4?")
    print(result)
    
    # Method 2
    result = agent_executor.invoke({"input": "What is 25 * 4?"})
    print(result)
