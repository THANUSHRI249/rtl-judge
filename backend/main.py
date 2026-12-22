from fastapi import FastAPI, HTTPException
from db import get_connection, init_db

app = FastAPI()
init_db()


@app.get("/hello")
def hello():
    return {"message": "hello from rtl"}


@app.get("/problems")
def list_problems():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM problems").fetchall()
    conn.close()
    return [dict(row) for row in rows]


@app.get("/problems/{problem_id}")
def get_problem(problem_id: int):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM problems WHERE id = ?", (problem_id,)
    ).fetchone()
    conn.close()
    if row is None:
        raise HTTPException(status_code=404, detail="Problem not found")
    return dict(row)