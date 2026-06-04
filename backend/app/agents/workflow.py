from app.agents.retriever_agent import retrieve_schema_context
from app.agents.sql_generator_agent import generate_sql
from app.agents.validator_agent import validate_sql
from app.agents.insight_agent import generate_insight
from app.services.query_service import execute_sql_query
from app.core.llm import llm


def run_query_workflow(question: str, db):
    print("\n=== AI SQL WORKFLOW START ===")

    # Step 1: Retrieve schema (RAG)
    print("Step 1: Retrieving schema...")
    schema = retrieve_schema_context(question)

    # Step 2: Generate SQL
    print("Step 2: Generating SQL...")
    sql = generate_sql(question, schema)
    print("Generated SQL:", sql)

    # Step 3: Validate SQL
    print("Step 3: Validating SQL...")
    is_valid, msg = validate_sql(sql)

    # 🔁 Auto-fix loop (1 retry)
    if not is_valid:
        print("Validation failed:", msg)
        print("Attempting auto-fix...")

        fix_prompt = f"""
The following SQL query is INVALID:

{sql}

Error:
{msg}

Fix the SQL using ONLY the table: tickets

STRICT RULES:
- Only SELECT queries
- No JOIN
- No explanation
- No markdown
- Output ONLY SQL

Correct SQL:
"""

        response = llm.invoke(fix_prompt)
        sql = response.content.strip()

        # Clean formatting
        sql = sql.replace("```sql", "").replace("```", "").strip()

        print("Fixed SQL:", sql)

        # Re-validate
        is_valid, msg = validate_sql(sql)

        if not is_valid:
            print("Auto-fix failed:", msg)
            return {
                "error": "SQL generation failed after retry",
                "sql": sql
            }

    # Step 4: Execute query
    print("Step 4: Executing SQL...")
    data = execute_sql_query(db, sql)

    # Step 5: Generate insight
    print("Step 5: Generating insight...")
    insight = generate_insight(question, data)

    print("=== WORKFLOW COMPLETE ===\n")

    return {
        "question": question,
        "sql_query": sql,
        "data": data,
        "insight": insight
    }