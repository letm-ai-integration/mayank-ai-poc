
from fastmcp import FastMCP
import sqlite3
import os

mcp = FastMCP("MayankDBPOCServer")

DB_PATH = "users.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@mcp.tool(description="Add a user to the database")
def add_user(name: str, email: str) -> str:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
    conn.commit()
    conn.close()
    return f"User {name} added successfully."

@mcp.tool(description="Fetch users whose email belongs to a specific domain")
def query_users_by_domain(domain: str) -> list:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT name, email FROM users WHERE email LIKE ?", (f"%@{domain}",))
    rows = cursor.fetchall()
    conn.close()
    return [{"name": r[0], "email": r[1]} for r in rows]

@mcp.tool(description="Return total number of users in database")
def count_users() -> int:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    count = cursor.fetchone()[0]
    conn.close()
    return count

if __name__ == "__main__":
    import sys
    print("DB MCP Server started", file=sys.stderr)
    mcp.run()
