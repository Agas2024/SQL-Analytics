from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.schema_metadata import SchemaMetadata
from app.schemas.admin_schema import SchemaUploadRequest
from app.services.schema_service import save_schema_metadata
from app.services.rag_service import build_vector_store


router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)


@router.post("/upload-schema")
def upload_schema(
    payload: SchemaUploadRequest,
    db: Session = Depends(get_db)
):
    saved = save_schema_metadata(db, payload)

    return {
        "message": "Schema uploaded successfully",
        "data": {
            "id": saved.id,
            "table_name": saved.table_name,
            "column_name": saved.column_name
        }
    }


@router.post("/rebuild-vector-db")
def rebuild_vector_db(
    db: Session = Depends(get_db)
):
    schema_rows = db.query(SchemaMetadata).all()

    build_vector_store(schema_rows)

    return {
        "message": "FAISS vector DB rebuilt successfully"
    }