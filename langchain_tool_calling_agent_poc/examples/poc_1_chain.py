from langchain_community.llms import Ollama
from langchain_core.prompts import PromptTemplate

# LLM
llm = Ollama(model="llama3.1")

prompt = PromptTemplate(
    input_variables=["topic"],
    template="Explain {topic} in very simple words and also in 1 line",
)

chain = prompt | llm


response = chain.invoke({"topic": "LangChain"})
print(response)
