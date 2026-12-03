import socket
import time

import trafilatura
from ddgs import DDGS
from trafilatura.settings import use_config

from db import save_page

# Give up on a slow page after 8 seconds instead of waiting ~30.
config = use_config()
config.set("DEFAULT", "DOWNLOAD_TIMEOUT", "8")


def is_online():
    """Quick check: can we reach the internet? (waits at most 2 seconds)"""
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=2).close()
        return True
    except OSError:
        return False


def web_search(query):
    """Search the web, read the pages, save them, return their text."""
    pages = []
    results = []

    t = time.perf_counter()
    for attempt in range(3):
        try:
            results = DDGS(timeout=8).text(query, max_results=2)
            break
        except Exception as e:
            print(f"Attempt {attempt + 1} failed:", e)
            time.sleep(2)
    print(f"search call: {time.perf_counter() - t:.1f}s")

    for r in results:
        t = time.perf_counter()
        html = trafilatura.fetch_url(r["href"], config=config)
        print(f"download: {time.perf_counter() - t:.1f}s  {r['href']}")
        if not html:
            print("Could not download:", r["href"])
            continue
        text = trafilatura.extract(html)
        if not text:
            print("No readable text:", r["href"])
            continue
        save_page(query, r["href"], text)   # save the FULL text
        pages.append(text[:2000])           # the model only gets 2000 chars

    print(f"{len(results)} results, {len(pages)} usable pages")
    return pages