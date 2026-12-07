
from enum import Enum

from pydantic import (
    BaseModel,
    Field,
    model_validator
)

class QueryType(str, Enum):

    FACT='fact'

    SUMMARY='summary'

    COMPLIANCE='compliance'


class Source(BaseModel):

    doc_id: str

    page: int = Field(ge=1)


class AnswerOutput(BaseModel):

    answer: str = Field(
        min_length=20,
        max_length=1000
    )

    confidence: float = Field(
        ge=0,
        le=1
    )

    sources: list[Source]

    @model_validator(mode="after")
    def validate_sources(self):

        if (
            self.confidence > 0.80
            and len(self.sources)==0
        ):

            raise ValueError(
                "High confidence requires source"
            )

        return self
