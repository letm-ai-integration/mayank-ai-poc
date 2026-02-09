import re
from src.core.llm_config import get_llm
from src.prompts.templates import TOOL_SELECTION_PROMPT, FINAL_ANSWER_PROMPT
from src.tools.registry import get_all_tools, get_tool

class AgentService:
    def __init__(self):
        self.llm = get_llm()
        self.tools = get_all_tools()
    
    def _get_tools_description(self) -> str:
        return "\n".join([f"- {name}: {tool.description}" for name, tool in self.tools.items()])
    
    def _parse_tool_response(self, response) -> tuple:
        # Convert AIMessage to string if needed
        response_text = response.content if hasattr(response, 'content') else str(response)
        response_lines = [line.strip() for line in response_text.split("\n") if line.strip()]
        tool_name = None
        tool_input = None
        
        for line in response_lines:
            if line.upper().startswith("TOOL:"):
                tool_name = line.split(":", 1)[1].strip()
            elif line.upper().startswith("INPUT:"):
                tool_input = line.split(":", 1)[1].strip()
        
        return tool_name, tool_input
    
    def _execute_tool(self, tool_name: str, tool_input: str) -> str:
        tool = get_tool(tool_name)
        if not tool:
            return f"Tool '{tool_name}' not found"
        
        try:
            if tool_name == "random_number_generator":
                numbers = re.findall(r"\d+", tool_input)
                if len(numbers) >= 2:
                    result = tool.invoke({"min_val": int(numbers[0]), "max_val": int(numbers[1])})
                else:
                    result = "Please provide two numbers for range"
            else:
                result = tool.invoke(tool_input)
            
            return result
        except Exception as e:
            return f"Tool execution error: {str(e)}"
    
    def run(self, query: str) -> str:
        print("="*60)
        print(f"USER QUERY: {query}")
        print("="*60)
        
        tools_desc = self._get_tools_description()
        
        print("\nSTEP 1: Analyzing query for tool selection...")
        tool_selection_input = TOOL_SELECTION_PROMPT.format(query=query, tools_desc=tools_desc)
        response = self.llm.invoke(tool_selection_input)
        
        tool_name, tool_input = self._parse_tool_response(response)
        
        if tool_name and tool_input:
            print(f"\nTOOL DETECTED: {tool_name}")
            print(f"TOOL INPUT: {tool_input}")
            
            print("\nSTEP 2: Executing tool...")
            tool_result = self._execute_tool(tool_name, tool_input)
            print(f"TOOL RESULT: {tool_result[:200]}...")  # First 200 chars
            
            print("\nSTEP 3: Generating final answer...")
            final_input = FINAL_ANSWER_PROMPT.format(query=query, tool_result=tool_result)
            final_answer = self.llm.invoke(final_input)
            
            result = final_answer.content if hasattr(final_answer, 'content') else str(final_answer)
            print(f"\nFINAL ANSWER: {result[:200]}...")
            print("="*60 + "\n")
            return result
        else:
            print("\nNO TOOL NEEDED - Direct answer")
            result = response.content if hasattr(response, 'content') else str(response)
            print(f"DIRECT ANSWER: {result[:200]}...")
            print("="*60 + "\n")
            return result
