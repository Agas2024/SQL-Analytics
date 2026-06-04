from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.query_schema import QueryRequest
from app.agents.workflow import run_query_workflow


router = APIRouter(prefix="/query", tags=["Query"])


@router.post("/ask")
def ask_query(payload: QueryRequest, db: Session = Depends(get_db)):
    result = run_query_workflow(payload.question, db)
    return result