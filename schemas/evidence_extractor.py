from pydantic import BaseModel
from pydantic import Field


class Source(BaseModel):
    doc_id: str
    page: int = Field(ge=1)


class Fact(BaseModel):
    fact: str


class ExtractionOutput(BaseModel):

    facts: list[Fact]

    sources: list[Source]
