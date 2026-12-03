from ddgs import DDGS

try:
    r = DDGS().text("Ballon d'Or winner", max_results=3)
    print(len(r), "results")
except Exception as e:
    print(type(e).__name__, "->", e)