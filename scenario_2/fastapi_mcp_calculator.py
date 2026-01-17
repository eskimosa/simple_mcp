from fastapi import FastAPI
from fastapi_mcp import FastApiMCP


app = FastAPI(title="Calculator API")

# Build API endpoints for the calculator
@app.post("/multiply")
def multiply_numbers(a: float, b: float):
    """
    Multiplies two numbers and returns result.
    """

    result = a * b
    return {"result": result}

@app.post("/add")   #http://localhost:8000/add
def add_numbers(x: float, y: float):
    """
    Adds two numbers and returns result.
    """

    result = x + y
    return {"result": result}

@app.post("/subtract")   #http://localhost:8000/subtract
def subtract_numbers(a: float, b: float):
    """
    Subtracts two numbers and returns result.
    """

    result = a - b
    return {"result": result}

@app.post("/divide")   #http://localhost:8000/divide
def divide_numbers(a: float, b: float):
    """
    Divides two numbers and returns result.
    """

    if b == 0:
        return {"error": "Cannot divide by zero."}

    result = a / b
    return {"result": result}

# Convert it to an MCP

mcp = FastApiMCP(app, name="Calculator MCP")
mcp.mount_http()



if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8002)