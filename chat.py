import ollama

MODEL = "gemma3:1b"
history = []

while True:
    user = input("You: ")
    if user.lower() in ("quit", "exit"):
        break

    history.append({"role": "user", "content": user})
    reply = ollama.chat(model=MODEL, messages=history)
    print("Assistant:", end="",flush=True)
    text = ""
    for chunk in ollama.chat(model=MODEL,messages=history,stream=True,keep_alive="30m"):
        piece =chunk["message"]["content"]
        print(piece, end="", flush=True)
        text += piece
    print()
    history.append({"role": "assistant", "content": text})
   
    
