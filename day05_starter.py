from pydantic import BaseModel, Field

from studybuddy.llm import get_llm


class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]


card_maker = get_llm().with_structured_output(FlashcardSet)
result = card_maker.invoke("Make 5 beginner flashcards about the context window of an LLM.")

for card in result.cards:
    print("Q:", card.question)
    print("A:", card.answer, "\n")


class QuizQuestion(BaseModel):
    question: str = Field(description="A short question")
    options: list[str] = Field(description="Four options")
    correct_index: int = Field(description="Index of the correct option, 0 to 3")


class QuizSet(BaseModel):
    questions: list[QuizQuestion]


quiz_maker = get_llm().with_structured_output(QuizSet)
quiz = quiz_maker.invoke("Make 3 beginner quiz questions about the context window of an LLM.")
for q in quiz.questions:
    if not 0 <= q.correct_index <= 3:
        raise ValueError(f"Wrong index: {q.correct_index}")
print("Index check passed")

score = 0
for q in quiz.questions:
    print("\n" + q.question)
    for i, option in enumerate(q.options):
        print(i, option)
    if int(input("Your answer (0 to 3): ")) == q.correct_index:
        score += 1
        print("Correct")
    else:
        print("Wrong. Correct answer:", q.options[q.correct_index])
print(f"\nScore: {score} of {len(quiz.questions)}")