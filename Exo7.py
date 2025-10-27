from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class NumberInput(BaseModel):
    numbers: List[int]

def compter_pairs_impairs(numbers: List[int]):
    pairs = 0
    impairs = 0
    for n in numbers:
        if n % 2 == 0:
            pairs = pairs + 1
        else:
            impairs = impairs + 1
    return {"nombres_pairs": pairs, "nombres_impairs": impairs}

@app.post("/compter")
def compter(data: NumberInput):
    resultat = compter_pairs_impairs(data.numbers)
    return resultat
