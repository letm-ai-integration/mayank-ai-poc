# Multi-Model FastAPI POC

FastAPI application with LangChain supporting multiple LLM models: Groq, Ollama, OpenAI, and HuggingFace.

## Architecture
```
Streamlit UI (Port 8501)
    ↓
    ↓ HTTP Requests
    ↓
FastAPI Backend (Port 8000)
    ↓
    ↓ LangChain
    ↓
LLM Models (Groq/Ollama/OpenAI/HuggingFace)
```

## Features
- 🚀 FastAPI backend with async support
- 🎨 Streamlit UI communicates with FastAPI via REST API
- 🔗 LangChain integration for unified interface
- 🔑 Environment-based configuration
- 🤖 Multiple model support:
  - **Groq**: Fast inference with llama models
  - **Ollama**: Local model execution
  - **OpenAI**: GPT models
  - **HuggingFace**: Open-source models

## Project Structure
```
multi_model_fastapi_poc/
├── main.py              # FastAPI application
├── streamlit_app.py     # Streamlit UI
├── config.py            # Environment config loader
├── .env                 # API keys and settings
├── requirements.txt     # Dependencies
└── README.md
```

## Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment
Update `.env` file with your API keys:
```env
GROQ_API_KEY=your_groq_key
OPENAI_API_KEY=your_openai_key
HUGGINGFACE_API_KEY=your_hf_key
OLLAMA_BASE_URL=http://localhost:11434
```

### 3. Start Ollama (Optional)
If using Ollama, ensure it's running:
```bash
ollama serve
```

## Run

### Start FastAPI Backend
```bash
python main.py
```
API runs on: http://localhost:8000
API Docs: http://localhost:8000/docs

### Start Streamlit UI (in another terminal)
```bash
streamlit run streamlit_app.py
```
UI opens automatically in browser

## Usage

### Via Streamlit UI (Recommended)
Streamlit UI sends HTTP requests to FastAPI backend:
1. Select model from dropdown (groq, ollama, openai, huggingface)
2. Enter your prompt
3. Click Send
4. Streamlit calls `http://localhost:8000/chat` API
5. View response from FastAPI

### Via Direct API Call
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"model_type": "groq", "prompt": "Hello!"}'
```

## Models Configuration

| Provider | Model | Config |
|----------|-------|--------|
| Groq | llama-3.1-70b-versatile | GROQ_MODEL |
| Ollama | llama3.1:latest | OLLAMA_MODEL |
| OpenAI | gpt-3.5-turbo | OPENAI_MODEL |
| HuggingFace | microsoft/DialoGPT-medium | HUGGINGFACE_MODEL |

## Tech Stack
- **FastAPI** - Backend REST API framework
- **Streamlit** - Frontend UI (communicates with FastAPI)
- **LangChain** - LLM orchestration layer
- **Python-dotenv** - Environment management

## API Examples

### Groq Example
```bash
curl -X POST "http://localhost:8000/chat" -H "Content-Type: application/json" -d "{\"model_type\": \"groq\", \"prompt\": \"Hello, how are you?\"}"
```

### Ollama Example
```bash
curl -X POST "http://localhost:8000/chat" -H "Content-Type: application/json" -d "{\"model_type\": \"ollama\", \"prompt\": \"Hello, how are you?\"}"
```

### OpenAI Example
```bash
curl -X POST "http://localhost:8000/chat" -H "Content-Type: application/json" -d "{\"model_type\": \"openai\", \"prompt\": \"Hello, how are you?\", \"openai_api_key\": \"your-key-here\"}"
```

## API Docs
Visit: http://localhost:8000/docs
