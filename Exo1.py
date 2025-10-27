from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TextInput(BaseModel):
    s: str

def long_palindrome(s: str) -> str:
    n = len(s)
    if n == 0:
        return ""

    start = 0
    max_length = 1

    for i in range(n):
        low = i - 1
        high = i + 1
        while low >= 0 and high < n and s[low] == s[high]:
            if high - low + 1 > max_length:
                start = low
                max_length = high - low + 1
            low -= 1
            high += 1

        low = i
        high = i + 1
        while low >= 0 and high < n and s[low] == s[high]:
            if high - low + 1 > max_length:
                start = low
                max_length = high - low + 1
            low -= 1
            high += 1

    return s[start:start + max_length]

@app.post("/plus-long-palindrome")
def get_long_palindrome(data: TextInput):
    result = long_palindrome(data.s)
    return {"plus_long_palindrome": result}
