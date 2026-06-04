from pydantic import BaseModel
from typing import Optional


class SchemaUploadRequest(BaseModel):
    table_name: str
    column_name: str
    data_type: str
    description: Optional[str] = None