from app.core.llm import llm


def generate_sql(question: str, schema_context: str):
    prompt = f"""
You are an expert MySQL query generator.

STRICT RULES:
- Only SELECT queries
- No explanation
- No markdown
- Use ONLY table: tickets
- Prefer GROUP BY + ORDER BY + LIMIT
- Avoid subqueries unless required

SCHEMA:
{schema_context}

User Question:
{question}

OUTPUT:
SELECT ...
"""

    response = llm.invoke(prompt)
    sql = response.content.strip()

    # 🔥 CLEANUP STEP (VERY IMPORTANT)
    sql = sql.replace("```sql", "").replace("```", "").strip()

    return sql