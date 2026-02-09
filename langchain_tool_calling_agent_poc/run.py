import gradio as gr
from src.services.agent_service import AgentService

agent = AgentService()

def gradio_interface(user_query):
    """Gradio interface function"""
    if not user_query.strip():
        return "Please enter a query!"
    
    try:
        result = agent.run(user_query)
        return result
    except Exception as e:
        return f"Error: {str(e)}"

def create_gradio_app():
    """Create Gradio interface"""
    examples = [
        "What is 25 * 4 + 15?",
        "What time is it now?",
        "Generate a random number between 1 and 50",
        "Count words in this text: 'LangChain makes AI development easy'",
        "What's the weather in Delhi?",
        "Search Wikipedia for Python programming language",
    ]
    
    interface = gr.Interface(
        fn=gradio_interface,
        inputs=gr.Textbox(
            label="Enter your query",
            placeholder="Ask me anything! I can calculate, tell time, generate random numbers, analyze text, get weather, or search Wikipedia.",
            lines=2,
        ),
        outputs=gr.Textbox(label="AI Response", lines=10),
        title="LangChain Tool Calling Agent",
        description="AI assistant with multiple tools: calculator, time, random numbers, text analysis, weather, and Wikipedia search.",
        examples=examples,
        theme=gr.themes.Soft(),
    )
    
    return interface

if __name__ == "__main__":
    app = create_gradio_app()
    app.launch(share=False)
