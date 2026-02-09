# LangChain Tool Calling Agent POC

AI agent using LangChain's ReAct agent framework with multiple tools.

## Features
- 🧮 **Calculator**: Mathematical calculations
- ⏰ **Time**: Current date and time
- 🎲 **Random Number**: Generate random numbers
- 📝 **Text Analysis**: Count characters and words
- 🌤️ **Weather**: Real-time weather information
- 📚 **Wikipedia**: Search Wikipedia articles

## Agent Types

### 1. LangChain ReAct Agent (Recommended)
- Uses LangChain's built-in ReAct agent
- Better reasoning and tool selection
- Handles complex multi-step queries

### 2. Custom Agent
- Manual prompt-based tool selection
- Simpler implementation
- Good for learning

## Architecture
```
User Query
    ↓
LangChain ReAct Agent
    ↓
Reasoning Loop (Thought → Action → Observation)
    ↓
Tool Execution
    ↓
Final Answer
```

## Project Structure
```
langchain_tool_calling_agent_poc/
├── src/
│   ├── services/
│   │   └── agent_service.py    # Main agent logic
│   ├── tools/
│   │   ├── calculator.py
│   │   ├── time_tool.py
│   │   ├── random_tool.py
│   │   ├── text_tool.py
│   │   ├── weather_tool.py
│   │   └── registry.py         # Tool registry
│   ├── core/
│   │   └── llm_config.py       # LLM configuration
│   ├── prompts/
│   │   └── templates.py        # Prompt templates
│   └── config/
│       └── settings.py         # Settings
├── run.py                      # Gradio UI entry point
├── .env                        # Environment variables
├── requirements.txt
└── README.md
```

## Setup

### 1. Install Ollama
```bash
# Download from https://ollama.ai
ollama pull llama3.1:latest
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# Windows
.\\venv\\Scripts\\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
Create `.env` file:
```env
OLLAMA_MODEL=llama3.1:latest
LOG_LEVEL=INFO
```

## Run

### Gradio UI
```bash
python run.py
```
Opens web interface at http://localhost:7860

## Usage Examples

### Calculator
```
Query: What is 25 * 4 + 15?
Response: The result is 115
```

### Time
```
Query: What time is it now?
Response: Current date and time: 2024-01-15 14:30:45
```

### Random Number
```
Query: Generate a random number between 1 and 100
Response: Random number between 1 and 100: 42
```

### Text Analysis
```
Query: Count words in 'LangChain makes AI easy'
Response: Text analysis - Characters: 26, Words: 4
```

### Weather
```
Query: What's the weather in Delhi?
Response: Weather in Delhi: Clear, Temperature: 25°C (77°F), Humidity: 45%
```

## How It Works

1. **Tool Selection**: LLM analyzes query and selects appropriate tool
2. **Tool Execution**: Selected tool is executed with parsed input
3. **Final Answer**: LLM generates natural language response from tool result

## Adding New Tools

1. Create tool in `src/tools/your_tool.py`:
```python
from langchain_core.tools import tool

@tool
def your_tool(input: str) -> str:
    \"\"\"Tool description\"\"\"
    # Implementation
    return result
```

2. Register in `src/tools/registry.py`:
```python
from src.tools.your_tool import your_tool

TOOLS_REGISTRY = {
    ...
    "your_tool": your_tool,
}
```

## Tech Stack
- **LangChain**: Agent framework
- **Ollama**: Local LLM
- **Gradio**: Web UI
- **Python**: 3.8+

