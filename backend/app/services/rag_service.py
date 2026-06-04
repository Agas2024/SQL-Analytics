import os

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from app.vectorstore.embeddings import embeddings

FAISS_PATH = "app/vectorstore/faiss_index"


def build_vector_store(schema_rows):
    docs = []
    table_map = {}

    for row in schema_rows:
        table = row.table_name

        if table not in table_map:
            table_map[table] = []

        table_map[table].append(
            f"{row.column_name} ({row.data_type}): {row.description}"
        )

    for table, columns in table_map.items():
        content = f"""
Table: {table}
Columns:
{chr(10).join(columns)}
"""
        docs.append(Document(page_content=content))

    vector_db = FAISS.from_documents(docs, embeddings)

    # ensure folder exists
    if not os.path.exists(FAISS_PATH):
        os.makedirs(FAISS_PATH)

    vector_db.save_local(FAISS_PATH)