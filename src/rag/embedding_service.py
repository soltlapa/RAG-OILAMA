from typing import List
from chromadb.utils.embedding_functions import OllamaEmbeddingFunction

ollama_ef = OllamaEmbeddingFunction(
    url="http://localhost:11434",
    model_name="nomic-embed-text"
)

def embed_chunk(chunk: str) -> List[float]:
    return ollama_ef([chunk])[0]