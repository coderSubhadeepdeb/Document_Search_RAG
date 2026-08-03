
from langchain_community.document_loaders import (
    WebBaseLoader,
    PyPDFLoader,
    TextLoader,
    PyPDFDirectoryLoader
)
from pathlib import Path
from typing import List, Union
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document;

class DocumentProcessor:
    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 50):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def load_from_url(self, url: str) -> List[Document]:
        loader = WebBaseLoader(url)
        return loader.load()

    def load_from_pdf_dir(self, directory: Union[str, Path]) -> List[Document]:
        """Load documents from all PDFs inside a directory"""
        loader = PyPDFDirectoryLoader(str(directory))
        return loader.load()

    def load_from_txt(self, path: Union[str, Path]) -> List[Document]:
        loader = TextLoader(str(path), encoding="utf-8")
        return loader.load()

    def load_from_pdf(self, file_path: Union[str, Path]) -> List[Document]:
        loader = PyPDFDirectoryLoader(str(file_path))
        return loader.load()


    def load_documents(self, sources: List[str]) -> List[Document]:
        docs: List[Document] = []
        for src in sources:
            if src.startswith("http://") or src.startswith("https://"):
                docs.extend(self.load_from_url(src))
            
            else:
                path = Path(src)
                
                if path.is_dir():  # Folder full of PDFs
                    docs.extend(self.load_from_pdf_dir(path))
                elif path.suffix.lower() == ".pdf":  # Handles a single PDF file
                    docs.extend(self.load_from_single_pdf(path))
                elif path.suffix.lower() == ".txt":  # Handles a single TXT file
                    docs.extend(self.load_from_txt(path))
                else:
                    raise ValueError(
                        f"Unsupported source type: {src}. "
                        "Use URL, .pdf file, .txt file, or PDF directory."
                    )
        return docs


    def split_documents(self, documents: List[Document]) -> List[Document]:
        return self.splitter.split_documents(documents)


    def process_urls(self, urls: List[str]) -> List[Document]:          
        docs = self.load_documents(urls)
        return self.split_documents(docs)