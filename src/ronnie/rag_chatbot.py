"""RAG Chatbot — loads PDF/TXT/HTML docs into ChromaDB, queries with Ollama enhancement.

Usage:
    python rag_chatbot.py           # chat using existing index
    python rag_chatbot.py --reload  # rebuild index from docs/ then chat
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

import chromadb
import ollama
import pypdf
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DOCS_DIR = BASE_DIR / "docs"
CHROMA_DIR = BASE_DIR / ".chroma"
COLLECTION_NAME = "documents"

CHUNK_SIZE = 600  # characters per chunk
CHUNK_OVERLAP = 80  # overlap between consecutive chunks
TOP_K = 4  # number of context chunks to retrieve
BATCH_SIZE = 100  # ChromaDB insert batch size

# Fallback model name — overridden at runtime by detect_model()
DEFAULT_MODEL = "llama3.2"


# ---------------------------------------------------------------------------
# Text utilities
# ---------------------------------------------------------------------------


def chunk_text(
    text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP
) -> list[str]:
    """Split *text* into overlapping fixed-size character chunks."""
    # Normalise whitespace
    text = re.sub(r"\s+", " ", text).strip()
    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


# ---------------------------------------------------------------------------
# Document loaders
# ---------------------------------------------------------------------------


def load_txt(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def load_pdf(path: Path) -> str:
    reader = pypdf.PdfReader(str(path))
    pages: list[str] = []
    for page in reader.pages:
        text = page.extract_text()
        if text:
            pages.append(text)
    return "\n".join(pages)


class _HTMLTextExtractor(HTMLParser):
    """Minimal HTML parser that strips tags and collects visible text."""

    _SKIP_TAGS = {"script", "style", "head", "meta", "link", "noscript"}

    def __init__(self) -> None:
        super().__init__()
        self._parts: list[str] = []
        self._skip = 0

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag.lower() in self._SKIP_TAGS:
            self._skip += 1

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() in self._SKIP_TAGS:
            self._skip = max(0, self._skip - 1)

    def handle_data(self, data: str) -> None:
        if self._skip == 0:
            text = data.strip()
            if text:
                self._parts.append(text)

    def get_text(self) -> str:
        return " ".join(self._parts)


def load_html(path: Path) -> str:
    raw = path.read_text(encoding="utf-8", errors="ignore")
    parser = _HTMLTextExtractor()
    parser.feed(raw)
    return parser.get_text()


def load_all_documents(docs_dir: Path) -> list[tuple[str, str]]:
    """Return a list of ``(filename, full_text)`` for every PDF and TXT in *docs_dir*."""
    results: list[tuple[str, str]] = []
    for path in sorted(docs_dir.iterdir()):
        suffix = path.suffix.lower()
        if suffix == ".txt":
            print(f"  [txt] {path.name}")
            results.append((path.name, load_txt(path)))
        elif suffix == ".pdf":
            print(f"  [pdf] {path.name}")
            results.append((path.name, load_pdf(path)))
        elif suffix in {".html", ".htm"}:
            print(f"  [html] {path.name}")
            results.append((path.name, load_html(path)))
    return results


# ---------------------------------------------------------------------------
# ChromaDB helpers
# ---------------------------------------------------------------------------


def build_collection(collection: chromadb.Collection, docs_dir: Path) -> None:
    """Chunk every document in *docs_dir* and upsert into *collection*."""
    print(f"\nIndexing documents from {docs_dir} …")
    docs = load_all_documents(docs_dir)

    if not docs:
        print("  No PDF or TXT files found — add files to docs/ and re-run.")
        return

    all_texts: list[str] = []
    all_ids: list[str] = []
    all_meta: list[dict] = []

    for source, text in docs:
        chunks = chunk_text(text)
        for i, chunk in enumerate(chunks):
            all_texts.append(chunk)
            all_ids.append(f"{source}::chunk_{i:04d}")
            all_meta.append({"source": source, "chunk_index": i})

    print(f"  Upserting {len(all_texts)} chunks …")
    for i in range(0, len(all_texts), BATCH_SIZE):
        collection.upsert(
            documents=all_texts[i : i + BATCH_SIZE],
            ids=all_ids[i : i + BATCH_SIZE],
            metadatas=all_meta[i : i + BATCH_SIZE],
        )
    print(f"  Done — {collection.count()} chunks in the index.\n")


def query_collection(
    collection: chromadb.Collection, query: str, top_k: int = TOP_K
) -> list[str]:
    """Return the *top_k* most relevant text chunks for *query*."""
    results = collection.query(query_texts=[query], n_results=top_k)
    return results["documents"][0]  # list[str]


# ---------------------------------------------------------------------------
# Ollama integration
# ---------------------------------------------------------------------------


def detect_model(preferred: str = DEFAULT_MODEL) -> str:
    """Return *preferred* if available, otherwise the first installed model."""
    try:
        response = ollama.list()
        names = [m.model for m in response.models]
        if not names:
            return preferred
        if preferred in names:
            return preferred
        # Try prefix match (e.g. "llama3.2" matches "llama3.2:latest")
        for name in names:
            if name.startswith(preferred):
                return name
        return names[0]
    except Exception:
        return preferred


def enhance_with_ollama(query: str, chunks: list[str], model: str) -> str:
    """Ask Ollama to answer *query* using only the supplied *chunks* as context.

    The model is instructed to:
    - Stay strictly on point with the retrieved context
    - Embellish and elaborate to make the answer clear and engaging
    - Not invent facts outside the context
    """
    context = "\n\n---\n\n".join(chunks)

    system = (
        "You are a helpful assistant that answers questions exclusively from the "
        "provided context. You must not add external facts or knowledge. "
        "However, you should write in a fluent, engaging style — elaborating on "
        "wording, explaining clearly, and making the answer pleasant to read — "
        "while keeping every statement grounded in the context given."
    )

    user_message = (
        f"Context:\n{context}\n\n"
        f"Question: {query}\n\n"
        "Answer using only the context above. Elaborate naturally but do not "
        "introduce facts that are not present in the context."
    )

    response = ollama.chat(
        model=model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user_message},
        ],
    )
    return response.message.content.strip()


# ---------------------------------------------------------------------------
# Main chat loop
# ---------------------------------------------------------------------------


def main() -> None:
    reload = "--reload" in sys.argv

    # --- ChromaDB setup ---
    client = chromadb.PersistentClient(path=str(CHROMA_DIR))
    collection = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=DefaultEmbeddingFunction(),
        metadata={"hnsw:space": "cosine"},
    )

    # --- Index documents ---
    if reload or collection.count() == 0:
        if not DOCS_DIR.exists():
            DOCS_DIR.mkdir(parents=True)
        build_collection(collection, DOCS_DIR)
        if collection.count() == 0:
            print(
                "Index is empty — add PDF or TXT files to the docs/ directory and re-run."
            )
            return
    else:
        print(f"Loaded existing index ({collection.count()} chunks).")

    # --- Detect Ollama model ---
    model = detect_model()
    print(f"Ollama model : {model}")
    print("Type your question, or 'quit' to exit.\n")

    # --- Chat loop ---
    while True:
        try:
            raw = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not raw:
            continue
        if raw.lower() in {"quit", "exit", "bye", "q"}:
            print("Goodbye!")
            break

        # Retrieve relevant chunks
        chunks = query_collection(collection, raw)
        if not chunks:
            print("Bot: I couldn't find anything relevant in the documents.\n")
            continue

        # Enhance and present
        try:
            answer = enhance_with_ollama(raw, chunks, model=model)
        except Exception as exc:
            print(f"Bot: (Ollama error — {exc})\n")
            continue

        print(f"\nBot: {answer}\n")


if __name__ == "__main__":
    main()
