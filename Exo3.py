from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class RomanInput(BaseModel):
    s: str

def romain_vers_entier(s: str) -> int:
    valeurs = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }

    total = 0
    precedent = 0

    for caractere in reversed(s):
        valeur = valeurs[caractere]
        if valeur < precedent:
            total = total - valeur
        else:
            total = total + valeur
            precedent = valeur

    return total

@app.post("/romain-vers-entier")
def convertir_romain(data: RomanInput):
    resultat = romain_vers_entier(data.s)
    return {"valeur_entière": resultat}
