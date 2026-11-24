from pydantic import BaseModel, Field, field_validator, model_validator

class GeneratedCard(BaseModel):
    question: str = Field(min_length=5, max_length=300)
    answer: str = Field(min_length=5, max_length=300)
    
    @field_validator("question", "answer")
    @classmethod
    def strip_whitespace(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("must not be blank")
        return value
    
class GeneratedCards(BaseModel):
    cards: list[GeneratedCard] = Field(min_length=1)