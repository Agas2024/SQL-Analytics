from sqlalchemy.orm import Session
from sqlalchemy import text


def execute_sql_query(db: Session, sql_query: str):
    result = db.execute(text(sql_query))
    rows = result.fetchall()

    # convert to list of dict
    data = [dict(row._mapping) for row in rows]

    return data