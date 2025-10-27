from fastapi import FastAPI

app = FastAPI()

def fizzbuzz_liste():
    resultat = []
    for i in range(1, 51):
        if i % 3 == 0 and i % 5 == 0:
            resultat.append("FizzBuzz")
        elif i % 3 == 0:
            resultat.append("Fizz")
        elif i % 5 == 0:
            resultat.append("Buzz")
        else:
            resultat.append(i)
    return resultat

@app.get("/fizzbuzz")
def get_fizzbuzz():
    return {"résultat": fizzbuzz_liste()}
