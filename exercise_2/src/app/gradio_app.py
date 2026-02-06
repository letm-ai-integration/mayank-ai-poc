import gradio as gr
from src.core.rag_pipeline import answer_query


def create_ui():
    iface = gr.Interface(
        fn=answer_query,
        inputs=gr.Textbox(lines=2, placeholder="Ask a question"),
        outputs=gr.Textbox(label="Answer"),
        title="RAG with Ollama",
        description="Ask questions from your PDF documents",
    )
    return iface


def launch_app():
    iface = create_ui()
    iface.launch(server_name="0.0.0.0", server_port=7860)
