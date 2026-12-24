from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from studybuddy.llm import get_llm

llm = get_llm()

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])
points_prompt = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points. Use simple words, at most 12 words per point:\n\n{text}"
)

explain_chain = explain_prompt | llm | StrOutputParser()
study_chain = explain_chain | (lambda text: {"text": text}) | points_prompt | llm | StrOutputParser()
