from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader
from langchain_core.documents import Document

def parse_file(file_path: str) -> list[Document]:
    path = Path(file_path)
    
    if path.suffix.lower() == ".pdf":
        loader = PyPDFLoader(file_path)
    elif path.suffix.lower() in [".docx", ".doc"]:
        loader = Docx2txtLoader(file_path)
    else:
        raise ValueError(f"Format non supporté: {path.suffix}")
    
    docs = loader.load()
    
    # Ajouter metadata importante
    for doc in docs:
        doc.metadata["source"] = path.name
        doc.metadata["file_path"] = str(path)
    
    return docs