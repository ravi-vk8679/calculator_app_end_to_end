from fastapi import FastAPI
from pydantic import BaseModel
from calculator import calculate
import uvicorn
import os

app = FastAPI(title="Simple API Backend")

# Define the structure of incoming data
class User_input(BaseModel):
    operation : str
    x : float
    y : float

@app.post("/calculate")
def operate(input:User_input):
    result = calculate(input.operation, input.x, input.y)
    return result

# if __name__ == "__main__":
#     HOST = os.getenv("HOST", "127.0.0.1")
#     PORT = int(os.getenv("PORT", 5000))

#     uvicorn.run("backend:app", host=HOST, port=PORT, reload=True)