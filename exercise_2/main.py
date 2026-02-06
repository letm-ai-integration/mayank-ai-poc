import uvicorn
import gradio as gr
from src.app.api import app
from src.app.gradio_app import create_ui

app = gr.mount_gradio_app(app, create_ui(), path="/")

if __name__ == "__main__":
    print("Starting server...")
    print("Fast API Docs available at: http://localhost:8000/docs")
    print("Gradio UI available at: http://localhost:8000/")
    uvicorn.run(app, host="0.0.0.0", port=8000)
