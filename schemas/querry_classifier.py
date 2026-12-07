from enum import Enum
from pydantic import BaseModel, Field


class QueryType(str, Enum):
    FACT = "fact"
    TABLE = "table"
    IMAGE = "image"


class QueryInput(BaseModel):
    question: str = Field(min_length=5)


class QueryOutput(BaseModel):
    query_type: QueryType
    confidence: float = Field(
        ge=0,
        le=1
    )