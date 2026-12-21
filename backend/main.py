from fastapi import FastAPI, HTTPException

app = FastAPI()

PROBLEMS = [
    {
        "id": 1,
        "title": "Half Adder",
        "difficulty": "Easy",
        "description": "Design a half adder with inputs a, b and outputs sum and carry.",
    },
    {
        "id": 2,
        "title": "2-to-1 Multiplexer",
        "difficulty": "Easy",
        "description": "Output a when sel is 0, and b when sel is 1.",
    },
    {
        "id": 3,
        "title": "D Flip-Flop",
        "difficulty": "Easy",
        "description": "Store input d on the rising edge of clk, with a synchronous reset.",
    },
    {
        "id": 4,
        "title": "4-bit Counter",
        "difficulty": "Medium",
        "description": "Count up on every rising clock edge and wrap around after 15.",
    },
]


@app.get("/hello")
def hello():
    return {"message": "hello from rtl"}


@app.get("/problems")
def list_problems():
    return PROBLEMS


@app.get("/problems/{problem_id}")
def get_problem(problem_id: int):
    for problem in PROBLEMS:
        if problem["id"] == problem_id:
            return problem
    raise HTTPException(status_code=404, detail="Problem not found")