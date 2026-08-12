from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import math

app = FastAPI(title="Calc API")

# Enable CORS for React local dev & Capacitor apps
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CalcRequest(BaseModel):
    category: str      # 'simple' or 'advanced'
    operation: str     # 'add', 'power', etc.
    a: float
    b: float | None = None

@app.post("/calculate")
def calculate(data: CalcRequest):
    cat, op = data.category, data.operation
    
    if cat == "simple":
        if op == "add": return {"result": data.a + data.b}
        if op == "subtract": return {"result": data.a - data.b}
        if op == "multiply": return {"result": data.a * data.b}
        if op == "divide":
            if data.b == 0: raise HTTPException(400, "Cannot divide by zero")
            return {"result": data.a / data.b}
            
    elif cat == "advanced":
        if op == "power": return {"result": math.pow(data.a, data.b)}
        if op == "sqrt":
            if data.a < 0: raise HTTPException(400, "Cannot root negative number")
            return {"result": math.sqrt(data.a)}

    raise HTTPException(400, "Invalid category or operation")