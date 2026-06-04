from app.core.llm import llm


def generate_insight(question: str, data):
    prompt = f"""
You are a business analyst.

User Question:
{question}

Query Result:
{data}

Give:
1. Key insight
2. Short explanation
"""

    response = llm.invoke(prompt)
    return response.content