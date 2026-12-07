from pydantic import (
    BaseModel,
    model_validator
)


class ValidationOutput(BaseModel):

    valid: bool

    citation_count: int

    @model_validator(mode="after")
    def check_citation(self):

        if self.valid and self.citation_count == 0:

            raise ValueError(
                "Valid answers must contain citations"
            )

        return self