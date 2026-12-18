import sqlite3
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import List, Optional
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "todos.db")

@dataclass
class Todo:
    id: Optional[int] = None
    task: str = ""
    done: bool = False

@contextmanager
def get_session():
    conn = sqlite3.connect(DB_PATH)
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    with get_session() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS todos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT NOT NULL,
                done INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()

@contextmanager
def get_session():
    if not os.path.exists(DB_PATH):
        init_db()
    conn = sqlite3.connect(DB_PATH)
    try:
        yield conn
    finally:
        conn.close()

def get_all_todos(session):
    """Get all todos from the database."""
    cursor = session.execute("SELECT id, task, done FROM todos ORDER BY created_at DESC")
    return [Todo(id=row[0], task=row[1], done=bool(row[2])) for row in cursor.fetchall()]

def create_todo(session, task):
    """Create a new todo."""
    cursor = session.execute("INSERT INTO todos (task, done) VALUES (?, ?)", (task, False))
    session.commit()
    return cursor.lastrowid

def update_todo(session, todo_id, task):
    """Update a todo."""
    result = session.execute(
        "UPDATE todos SET task = ? WHERE id = ?",
        (task, todo_id)
    )
    session.commit()
    return result.rowcount > 0

def delete_todo(session, todo_id):
    """Delete a todo."""
    result = session.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    session.commit()
    return result.rowcount > 0
