import time

from brain import ask_model
from db import init_db, find_pages
from web import web_search, is_online

init_db()


def build_prompt(question, pages):
    context = "\n\n".join(pages)
    return f"""Answer the question using only the web text below.
If the text does not contain the answer, say you don't know.
Answer in 2 or 3 clear sentences.

WEB TEXT:
{context}

QUESTION:
{question}"""


while True:
    question = input("Ask: ")
    if question.lower() in ("quit", "exit"):
        break

    t0 = time.perf_counter()

    if is_online():
        pages = web_search(question)
        source = "the web"
    else:
        pages = []

    if not pages:
        pages = find_pages(question)
        source = "your saved library"

    t1 = time.perf_counter()

    if not pages:
        print("Callie: I couldn't reach the web and I have nothing saved about that.")
        continue

    print(f"(answering from {source})")
    prompt = build_prompt(question, pages)
    print("Callie: ", end="")
    ask_model(prompt)
    t2 = time.perf_counter()

    print(f"[search: {t1 - t0:.1f}s | model: {t2 - t1:.1f}s]")