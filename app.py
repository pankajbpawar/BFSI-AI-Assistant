from fastapi import FastAPI
from similarity import find_best_match
from rag import get_policy_answer
import subprocess

app = FastAPI()

@app.get("/chat")
def chat(query: str):

    result = find_best_match(query)
    if result:
        return {"response": result}

    if "interest" in query or "emi" in query:
        return {"response": get_policy_answer(query)}

    output = subprocess.run(
        ["ollama", "run", "llama3", query],
        capture_output=True,
        text=True
    )

    return {"response": output.stdout}
