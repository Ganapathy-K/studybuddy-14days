from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

llm = get_llm()

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])
points_prompt = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points. Use simple words, at most 12 words per point:\n\n{text}"
)
summarise_prompt = ChatPromptTemplate.from_template("Summarise for a beginner in 5 bullets:\n\n{text}")

explain_chain = explain_prompt | llm | StrOutputParser()
study_chain = explain_chain | (lambda text: {"text": text}) | points_prompt | llm | StrOutputParser()
summarise_chain = summarise_prompt | llm | StrOutputParser()


def make_flashcards(topic):
    """Return 5 flashcards on the topic, to revise it."""
    return llm.with_structured_output(FlashcardSet).invoke(f"Make 5 beginner flashcards about {topic}.")


def make_quiz(topic):
    """Return 3 quiz questions on the topic, to test yourself."""
    return llm.with_structured_output(QuizSet).invoke(f"Make 3 beginner quiz questions about {topic}.")


def summarise_docs(docs):
    """Return one summary of all the documents, with map-reduce, to cover every page."""
    summaries = summarise_chain.batch([{"text": doc.page_content} for doc in docs])
    return summarise_chain.invoke({"text": "\n\n".join(summaries)})
