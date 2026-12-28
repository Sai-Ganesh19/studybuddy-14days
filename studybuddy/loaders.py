
from pathlib import Path
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    WebBaseLoader
)


def load_all(folder="data"):
    """Load PDFs, text notes and webpages from a folder."""

    documents = []
    folder_path = Path(folder)

    for file_path in folder_path.iterdir():

        if file_path.suffix.lower() == ".pdf":
            loader = PyPDFLoader(str(file_path))
            documents.extend(loader.load())

        elif file_path.suffix.lower() == ".txt":

            if file_path.name == "web_sources.txt":
                continue

            loader = TextLoader(
                str(file_path),
                encoding="utf-8"
            )
            documents.extend(loader.load())

    # Load actual webpage content from URLs
    web_sources = folder_path / "web_sources.txt"

    if web_sources.exists():
        with open(web_sources, "r", encoding="utf-8") as file:
            urls = [
                line.strip()
                for line in file
                if line.strip().startswith(("http://", "https://"))
            ]

        for url in urls:
            loader = WebBaseLoader(url)
            documents.extend(loader.load())

    return documents
