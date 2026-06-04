def validate_sql(sql_query: str):
    if not sql_query:
        return False, "Empty SQL query"

    sql = sql_query.strip().lower()

    # 🔹 Extract only SQL part if LLM added extra text
    if "select" in sql:
        sql = sql[sql.index("select"):]

    # ❌ Only SELECT allowed
    if not sql.startswith("select"):
        return False, "Only SELECT queries allowed"

    # ❌ Block joins & unknown tables
    if "join" in sql:
        return False, "JOIN not allowed"

    if "employees" in sql or "users" in sql:
        return False, "Invalid table used"

    # ❌ Ensure correct table
    if "tickets" not in sql:
        return False, "Only tickets table allowed"

    # ❌ Block dangerous operations
    blocked_keywords = ["drop", "delete", "update", "insert", "alter"]
    for keyword in blocked_keywords:
        if keyword in sql:
            return False, f"Blocked keyword: {keyword}"

    return True, "Valid SQL"