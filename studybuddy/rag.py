from pathlib import Path

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from studybuddy.kb import get_retriever
from studybuddy.llm import get_llm

rag_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Answer only from the context below, in under 80 words. Add nothing from memory. "
     "If the answer is not in it, reply only \"I don't know from these notes.\" with no sources. "
     "Otherwise, end with the sources you used, exactly as written in the square brackets.\n\n"
     "Context:\n{context}"),
    ("human", "{question}"),
])
retriever = get_retriever(k=6)


def name_source(doc):
    """Return the file name and page of a chunk, to check the answer."""
    name = Path(doc.metadata["source"]).name
    page = doc.metadata.get("page")
    return name if page is None else f"{name}, page {page + 1}"  # the loader counts pages from 0


def format_docs(docs):
    """Return the chunks as one text with their sources, to put in the prompt."""
    return "\n\n".join(f"[{name_source(doc)}]\n{doc.page_content}" for doc in docs)


rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | rag_prompt | get_llm(temperature=0) | StrOutputParser()
)
