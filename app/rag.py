"""Minimal RAG: chunk .rst docs, retrieve with BM25, answer with Ollama."""
import re
from dataclasses import dataclass
from functools import lru_cache

import ollama
from rank_bm25 import BM25Okapi

from app.config import CHUNK_WORDS, DOCS_DIR, FALLBACK, MODEL, TOP_K

PROMPT = """Answer the question using ONLY the context below.
If the answer is not in the context, reply exactly: {fallback}

Context:
{context}

Question: {question}"""


@dataclass
class Result:
    answer: str
    sources: list[str]


def tokenize(text: str) -> list[str]:
    return re.findall(r"\w+", text.lower())


@lru_cache(maxsize=1)
def load_index() -> tuple[list[tuple[str, str]], BM25Okapi]:
    """Split every .rst file into ~CHUNK_WORDS-word chunks and build a BM25 index."""
    chunks = []  # (source, text)
    for path in sorted(DOCS_DIR.rglob("*.rst")):
        words = path.read_text(encoding="utf-8").split()
        source = path.relative_to(DOCS_DIR).as_posix()
        for i in range(0, len(words), CHUNK_WORDS):
            chunks.append((source, " ".join(words[i : i + CHUNK_WORDS])))
    return chunks, BM25Okapi([tokenize(text) for _, text in chunks])


def retrieve(question: str, k: int = TOP_K) -> list[tuple[str, str]]:
    chunks, bm25 = load_index()
    scores = bm25.get_scores(tokenize(question))
    best = sorted(range(len(chunks)), key=lambda i: scores[i], reverse=True)[:k]
    return [chunks[i] for i in best]


def ask(question: str) -> Result:
    hits = retrieve(question)
    context = "\n\n".join(f"[{src}]\n{text}" for src, text in hits)
    prompt = PROMPT.format(fallback=FALLBACK, context=context, question=question)
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0},
    )
    answer = response["message"]["content"].strip()
    if FALLBACK.rstrip(".").lower() in answer.lower():
        return Result(answer=FALLBACK, sources=[])
    return Result(answer=answer, sources=list(dict.fromkeys(src for src, _ in hits)))
