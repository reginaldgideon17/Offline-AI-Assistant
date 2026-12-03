import ollama

MODEL = "gemma3:1b"


def ask_model(prompt):
    """Send a prompt to the local model, print the answer as it streams."""
    text = ""
    for chunk in ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        stream=True,
        keep_alive="30m",
    ):
        piece = chunk["message"]["content"]
        print(piece, end="", flush=True)
        text += piece
    print()
    return text