from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]


class QuizQuestion(BaseModel):
    question: str = Field(description="A short question")
    options: list[str] = Field(description="Four options")
    correct_index: int = Field(description="Index of the correct option, 0 to 3")


class QuizSet(BaseModel):
    questions: list[QuizQuestion]
