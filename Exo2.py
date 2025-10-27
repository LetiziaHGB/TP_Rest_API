from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TextInput(BaseModel):
    s: str

def calculer_score(s: str) -> int:
    score = 0
    for i in range(len(s) - 1):
        diff = abs(ord(s[i]) - ord(s[i + 1]))
        score = score + diff
    return score

@app.post("/score")
def get_score(data: TextInput):
    result = calculer_score(data.s)
    return {"score": result}
