import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "judge.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # lets us read columns by name
    return conn


def init_db():
    conn = get_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS problems (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            difficulty TEXT NOT NULL,
            description TEXT NOT NULL
        )
        """
    )

    count = conn.execute("SELECT COUNT(*) FROM problems").fetchone()[0]
    if count == 0:
        seed = [
            ("Half Adder", "Easy", "Design a half adder with inputs a, b and outputs sum and carry."),
            ("2-to-1 Multiplexer", "Easy", "Output a when sel is 0, and b when sel is 1."),
            ("D Flip-Flop", "Easy", "Store input d on the rising edge of clk, with a synchronous reset."),
            ("4-bit Counter", "Medium", "Count up on every rising clock edge and wrap around after 15."),
        ]
        conn.executemany(
            "INSERT INTO problems (title, difficulty, description) VALUES (?, ?, ?)",
            seed,
        )

    conn.commit()
    conn.close()