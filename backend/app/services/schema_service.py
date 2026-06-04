from sqlalchemy.orm import Session

from app.models.schema_metadata import SchemaMetadata
from app.schemas.admin_schema import SchemaUploadRequest


def save_schema_metadata(
    db: Session,
    payload: SchemaUploadRequest
):
    schema = SchemaMetadata(
        table_name=payload.table_name,
        column_name=payload.column_name,
        data_type=payload.data_type,
        description=payload.description,
        embedding_status="pending"
    )

    db.add(schema)
    db.commit()
    db.refresh(schema)

    return schema