"""Index PDF notes in ChromaDB and search them."""
import chromadb
from pypdf import PdfReader

_notes = chromadb.PersistentClient(path="chroma_db").get_or_create_collection("notes")


def add_pdf(file, name: str) -> int:
    text = " ".join(page.extract_text() or "" for page in PdfReader(file).pages)
    chunks = [text[i:i + 1000] for i in range(0, len(text), 800) if text[i:i + 1000].strip()]
    if chunks:
        _notes.upsert(ids=[f"{name}-{i}" for i in range(len(chunks))], documents=chunks,
                      metadatas=[{"source": name}] * len(chunks))
    return len(chunks)


def search_notes(query: str) -> str:
    """Search the student's uploaded notes for passages about a query."""
    found = _notes.query(query_texts=[query], n_results=4)
    passages = [f"[{m['source']}] {d}" for d, m in zip(found["documents"][0], found["metadatas"][0])]
    return "\n\n".join(passages) or "No notes uploaded yet."
