from langchain_community.chat_models import ChatOllama

llm = ChatOllama(
    model="mistral",   # or "gemma:2b" if mistral crashes
    temperature=0
)