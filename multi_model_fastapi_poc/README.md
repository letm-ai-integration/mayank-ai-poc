# Multi-Model FastAPI POC

FastAPI application with LangChain supporting multiple LLM models: Groq, Ollama, OpenAI, and HuggingFace.

## Architecture
```
Streamlit UI (Port 8501)
    ↓ HTTP Requests
FastAPI Backend (Port 8000)
    ↓ Service Layer
LLM Clients (Groq/Ollama/OpenAI/HuggingFace)
    ↓ LangChain
LLM Models
```

## Features
- 🚀 FastAPI backend with async support
- 🎨 Streamlit UI communicates with FastAPI via REST API
- 🔗 LangChain integration for unified interface
- 🛠️ Clean architecture with service layer and client separation
- 🔑 Environment-based configuration
- 🤖 Multiple model support:
  - **Groq**: Fast inference with llama models
  - **Ollama**: Local model execution
  - **OpenAI**: GPT models
  - **HuggingFace**: Open-source models

## Project Structure
```
multi_model_fastapi_poc/
├── app/
│   ├── clients/              # LLM client implementations
│   │   ├── groq_client.py
│   │   ├── openai_client.py
│   │   ├── ollama_client.py
│   │   └── huggingface_client.py
│   ├── services/             # Business logic layer
│   │   └── llm_service.py
│   ├── routers/              # API endpoints
│   │   └── chat.py
│   ├── models/               # Pydantic schemas
│   │   └── schemas.py
│   ├── config/               # Configuration
│   │   ├── settings.py
│   │   └── constants.py
│   └── main.py               # FastAPI app initialization
├── run.py                    # FastAPI entry point
├── ui.py                     # Streamlit UI
├── .env                      # API keys (not in git)
├── .env.example              # Environment template
├── .gitignore                # Git ignore rules
├── requirements.txt          # Dependencies
└── README.md
```

## Setup

### 1. Clone & Navigate
```bash
cd multi_model_fastapi_poc
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# Windows
.\venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment
Copy `.env.example` to `.env` and update with your API keys:
```bash
cp .env.example .env
```

Edit `.env`:
```env
GROQ_API_KEY=your_groq_key
OPENAI_API_KEY=your_openai_key
HUGGINGFACE_API_KEY=your_hf_key
OLLAMA_BASE_URL=http://localhost:11434
```

### 5. Start Ollama (Optional)
If using Ollama, ensure it's running:
```bash
ollama serve
```

## Run

### Start FastAPI Backend
```bash
python run.py
```
- API: http://localhost:8000
- Docs: http://localhost:8000/docs

### Start Streamlit UI (in another terminal)
```bash
streamlit run ui.py
```
- UI opens automatically in browser

## Usage

### Via Streamlit UI (Recommended)
1. Select model from dropdown (groq, ollama, openai, huggingface)
2. Enter your prompt
3. Click Send
4. Streamlit calls FastAPI `/chat` endpoint
5. View response

### Via Direct API Call
```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"model_type": "groq", "prompt": "Hello!"}'
```

### Via Python
```python
import requests

response = requests.post(
    "http://localhost:8000/chat",
    json={"model_type": "groq", "prompt": "Hello!"}
)
print(response.json())
```

## Models Configuration

| Provider | Model | Config Variable |
|----------|-------|----------------|
| Groq | llama-3.1-70b-versatile | GROQ_MODEL |
| Ollama | llama3.1:latest | OLLAMA_MODEL |
| OpenAI | gpt-3.5-turbo | OPENAI_MODEL |
| HuggingFace | microsoft/DialoGPT-medium | HUGGINGFACE_MODEL |

## Architecture Details

### Service Layer Pattern
- **Routers**: Handle HTTP requests/responses
- **Services**: Business logic and orchestration
- **Clients**: LLM-specific implementations
- **Models**: Request/response schemas
- **Config**: Environment and constants

### Benefits
- ✅ Separation of concerns
- ✅ Easy to test
- ✅ Easy to add new models
- ✅ Clean and maintainable

## Tech Stack
- **FastAPI** - Backend REST API framework
- **Streamlit** - Frontend UI
- **LangChain** - LLM orchestration
- **Pydantic** - Data validation
- **Python-dotenv** - Environment management

## API Documentation

Visit http://localhost:8000/docs for interactive API documentation (Swagger UI).

## Contributing

1. Add new client in `app/clients/`
2. Register in `app/services/llm_service.py`
3. Update `.env.example` with new config
4. Test and commit

## License

MIT
