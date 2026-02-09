from langchain_core.prompts import PromptTemplate

TOOL_SELECTION_PROMPT = PromptTemplate(
    input_variables=["query", "tools_desc"],
    template="""
You are a helpful AI assistant with access to specialized tools. 

Available Tools:
{tools_desc}

User Query: {query}

Instructions:
- If the query requires a tool, respond EXACTLY in this format:
TOOL: tool_name
INPUT: tool_input

- If no tool is needed, just provide a direct answer.

Response:""",
)

FINAL_ANSWER_PROMPT = PromptTemplate(
    input_variables=["query", "tool_result"],
    template="""
Original Query: {query}
Tool Result: {tool_result}

Please provide a clear and helpful final answer based on the tool result:""",
)
