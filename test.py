from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

@app.get("/ashish/myapp/swag")
def add(a:int,b:int):
    return a+b

class multiplication(BaseModel):
    a:int
    b:int
@app.post("/multiply")
def multiply(a:int,b:int):
    return a * b

#@app.post("/multiply")
#def multiplyModel(model:multiplication):
#    return multiply(model.a, model.b)
print(add(3,4))