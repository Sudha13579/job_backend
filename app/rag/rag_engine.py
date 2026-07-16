# """
# RAG pipeline using OpenAI's embedding API instead of a local model.
# This avoids heavy local ML libraries (torch) entirely — everything
# runs through simple API calls.
# """
# import numpy as np
# from openai import OpenAI

# from app.rag.interview_data import INTERVIEW_DOCS
# from app.config import OPENAI_API_KEY

# if not OPENAI_API_KEY:
#     raise RuntimeError(
#         "OPENAI_API_KEY is required for the chatbot to work. "
#         "Add it to your .env file."
#     )

# _client = OpenAI(api_key=OPENAI_API_KEY)

# _doc_texts = [d["text"] for d in INTERVIEW_DOCS]
# _doc_ids = [d["id"] for d in INTERVIEW_DOCS]


# def _embed(texts: list[str]) -> np.ndarray:
#     response = _client.embeddings.create(model="text-embedding-3-small", input=texts)
#     vectors = np.array([item.embedding for item in response.data])
#     norms = np.linalg.norm(vectors, axis=1, keepdims=True)
#     return vectors / norms


# _doc_embeddings = _embed(_doc_texts)


# def retrieve(question: str, k: int = 3):
#     query_vec = _embed([question])[0]
#     scores = _doc_embeddings @ query_vec
#     top_k_idx = np.argsort(scores)[::-1][:k]
#     return [
#         {"id": _doc_ids[i], "text": _doc_texts[i], "score": float(scores[i])}
#         for i in top_k_idx
#     ]


# def generate_answer(question: str, role_target: str = "Software Engineer") -> dict:
#     retrieved = retrieve(question, k=3)
#     context = "\n\n".join([f"[{d['id']}]: {d['text']}" for d in retrieved])

#     prompt = f"""You are an expert interview coach helping a candidate prepare
# for a "{role_target}" role.

# Use the following reference material to ground your answer. If the material
# doesn't fully cover the question, use your own general interview-coaching
# knowledge, but prioritize the reference material.

# Reference material:
# {context}

# Candidate's question: {question}

# Give a clear, encouraging, and practical answer. Use short paragraphs or
# bullet points where helpful.
# """

#     response = _client.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[{"role": "user", "content": prompt}],
#         temperature=0.5,
#     )
#     answer = response.choices[0].message.content

#     return {
#         "answer": answer,
#         "sources": [d["id"] for d in retrieved],
#     }
"""
RAG pipeline using:
- TF-IDF (scikit-learn) for retrieval -- pure math, no torch, no API calls needed
- Groq (Llama models) for generation -- fast, free tier available

Groq's API is OpenAI-compatible, so we reuse the `openai` Python package
and just point it at Groq's base_url instead of OpenAI's.
"""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from openai import OpenAI

from app.rag.interview_data import INTERVIEW_DOCS
from app.config import GROQ_API_KEY

if not GROQ_API_KEY:
    raise RuntimeError(
        "GROQ_API_KEY is required for the chatbot to work. "
        "Add it to your .env file."
    )

# Groq client -- same OpenAI SDK, different base_url
_client = OpenAI(api_key=GROQ_API_KEY, base_url="https://api.groq.com/openai/v1")

_doc_texts = [d["text"] for d in INTERVIEW_DOCS]
_doc_ids = [d["id"] for d in INTERVIEW_DOCS]

# Build the TF-IDF index once at startup
_vectorizer = TfidfVectorizer(stop_words="english")
_doc_matrix = _vectorizer.fit_transform(_doc_texts)


def retrieve(question: str, k: int = 3):
    query_vec = _vectorizer.transform([question])
    scores = cosine_similarity(query_vec, _doc_matrix)[0]
    top_k_idx = scores.argsort()[::-1][:k]
    return [
        {"id": _doc_ids[i], "text": _doc_texts[i], "score": float(scores[i])}
        for i in top_k_idx
    ]


def generate_answer(question: str, role_target: str = "Software Engineer") -> dict:
    retrieved = retrieve(question, k=3)
    context = "\n\n".join([f"[{d['id']}]: {d['text']}" for d in retrieved])

    prompt = f"""You are an expert interview coach helping a candidate prepare
for a "{role_target}" role.

Use the following reference material to ground your answer. If the material
doesn't fully cover the question, use your own general interview-coaching
knowledge, but prioritize the reference material.

Reference material:
{context}

Candidate's question: {question}

Give a clear, encouraging, and practical answer. Use short paragraphs or
bullet points where helpful.
"""

    response = _client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5,
    )
    answer = response.choices[0].message.content

    return {
        "answer": answer,
        "sources": [d["id"] for d in retrieved],
    }