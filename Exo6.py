from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TemperatureInput(BaseModel):
    temp: str 

def convertir_temperature(temp: str) -> str:
    valeur = int(temp[:-1])
    unite = temp[-1].upper()

    if unite == "F":
        celsius = (valeur - 32) * 5 / 9
        return f"{celsius:.1f}°C"
    elif unite == "C":
        fahrenheit = (valeur * 9 / 5) + 32
        return f"{fahrenheit:.1f}°F"
    else:
        return "Unité non reconnue. Utilisez 'C' ou 'F'."

@app.post("/convertir")
def convertir(data: TemperatureInput):
    resultat = convertir_temperature(data.temp)
    return {"conversion": resultat}
