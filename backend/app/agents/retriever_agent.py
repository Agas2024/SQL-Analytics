from langchain_community.vectorstores import FAISS
from app.vectorstore.embeddings import embeddings

FAISS_PATH = "app/vectorstore/faiss_index"


def retrieve_schema_context(question: str):
    vector_db = FAISS.load_local(
        FAISS_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )

    docs = vector_db.similarity_search(question, k=2)

    return "\n".join([doc.page_content for doc in docs])