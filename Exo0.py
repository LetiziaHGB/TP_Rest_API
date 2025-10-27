from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TextInput(BaseModel):
    phrase: str

@app.post("/longueur-dernier-mot")
def longueur_dernier_mot(data: TextInput):
    mots = data.phrase.strip().split()
    if not mots:
        return {"longueur": 0}
    dernier_mot = mots[-1]
    return {"longueur": len(dernier_mot)}
