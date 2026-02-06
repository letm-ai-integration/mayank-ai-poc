from openai import OpenAI
from config.settings import OLLAMA_BASE_URL, LLM_MODEL_NAME

client = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")


def generate(prompt: str) -> str:
    print(f"\n[OLLAMA CALL] Sending prompt to {LLM_MODEL_NAME}...")
    # print(f"Prompt: {prompt}")

    response = client.chat.completions.create(
        model=LLM_MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    content = response.choices[0].message.content
    print(f"[OLLAMA RESPONSE] Received {len(content)} chars.")
    return content
