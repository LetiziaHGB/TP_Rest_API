from fastapi import FastAPI

app = FastAPI()

def trouver_nombre():
    resultats = []
    for x in range(1500, 2701):
        if x % 7 == 0 and x % 5 == 0:
            resultats.append(x)
    return resultats

@app.get("/nombres-divisibles")
def get_nombre():
    nombres = trouver_nombre()
    return {"nombres": nombres}
