import time

from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from studybuddy.llm import get_llm

pdf_docs = PyPDFLoader("data/wikipedia_rag.pdf").load()
web_docs = WebBaseLoader("https://en.wikipedia.org/wiki/Large_language_model").load()
text_docs = TextLoader("data/my_notes.txt", encoding="utf-8").load()

for name, docs in [("PDF", pdf_docs), ("Web page", web_docs), ("Text file", text_docs)]:
    print(name, len(docs), docs[0].metadata)

prompt = ChatPromptTemplate.from_template("Summarise for a beginner in 5 bullets:\n\n{text}")
summarise = prompt | get_llm() | StrOutputParser()

# Stuff: all the text in 1 prompt (first 8,000 characters of the web page)
start = time.time()
web_summary = summarise.invoke({"text": web_docs[0].page_content[:8000]})
print(f"\nStuff, web page ({time.time() - start:.1f}s)\n{web_summary}")

# Map-reduce: summarise each page, then summarise the summaries
start = time.time()
page_summaries = summarise.batch([{"text": doc.page_content} for doc in pdf_docs])
pdf_summary = summarise.invoke({"text": "\n\n".join(page_summaries)})
print(f"\nMap-reduce, PDF ({time.time() - start:.1f}s)\n{pdf_summary}")
