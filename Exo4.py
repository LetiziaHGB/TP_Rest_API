from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()
class DigitInput(BaseModel):
    digits: List[int]

def incrementer(digits: List[int]) -> List[int]:
    n = len(digits)
    for i in range(n - 1, -1, -1):
        if digits[i] < 9:
            digits = digits[i] + 1
            return digits
        digits[i] = 0
    return [1] + digits

@app.post("/incrementer")
def incrementer_tableau(data: DigitInput):
    resultat = incrementer(data.digits)
    return {"résultat": resultat}
