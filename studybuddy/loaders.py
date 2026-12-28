from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader, TextLoader


def load_all(folder):
    """Return the documents from every PDF and text file in the folder, to summarise them."""
    docs = []
    for path in sorted(Path(folder).iterdir()):
        if path.suffix == ".pdf":
            docs += PyPDFLoader(str(path)).load()
        elif path.suffix == ".txt":
            docs += TextLoader(str(path), encoding="utf-8").load()
    return docs
