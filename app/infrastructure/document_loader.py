import os
import requests
from tempfile import NamedTemporaryFile 
from langchain_community.document_loaders import TextLoader, JSONLoader, UnstructuredHTMLLoader, CSVLoader, PyPDFLoader, UnstructuredWordDocumentLoader, WebBaseLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter, CharacterTextSplitter, RecursiveJsonSplitter


def load_and_split_url(url: str):
    """Load and split documents from a webpage URL"""
    loader = WebBaseLoader(url)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    return splitter.split_documents(docs)


def load_and_split_text(file_path: str):
    """Load and split plain text files"""
    loader = TextLoader(file_path, encoding="utf-8")
    docs = loader.load()
    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    return splitter.split_documents(docs)


def load_and_split_json(file_path: str):
    """Load and split JSON files"""
    loader = JSONLoader(file_path, jq_schema=".", text_content=False)
    docs = loader.load()
    splitter = RecursiveJsonSplitter(max_chunk_size=500)
    return splitter.split_json(docs)


def load_and_split_html(file_path: str):
    """Load and split HTML files"""
    loader = UnstructuredHTMLLoader(file_path)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    return splitter.split_documents(docs)


def load_and_split_csv(file_path: str):
    """Load and split CSV files"""
    loader = CSVLoader(file_path)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    return splitter.split_documents(docs)


def load_and_split_pdf(file_path: str):
    """Load and split PDF files"""
    loader = PyPDFLoader(file_path)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    return splitter.split_documents(docs)


def load_and_split_word(file_path: str):
    """Load and split Word (.docx) files"""
    loader = UnstructuredWordDocumentLoader(file_path)
    docs = loader.load()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    return splitter.split_documents(docs)


def load_document(file_path: str):
    """Auto-detect file type and load accordingly"""
    ext = os.path.splitext(file_path)[-1].lower()
    if ext == ".txt":
        return load_and_split_text(file_path)
    elif ext == ".json":
        return load_and_split_json(file_path)
    elif ext == ".html":
        return load_and_split_html(file_path)
    elif ext == ".csv":
        return load_and_split_csv(file_path)
    elif ext == ".pdf":
        return load_and_split_pdf(file_path)
    elif ext == ".docx":
        return load_and_split_word(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")

