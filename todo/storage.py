import sqlite3
from .models import Task

DB_PATH = "todos.db"

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_conn() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                done INTEGER DEFAULT 0,
                priority TEXT DEFAULT 'medium',
                created_at TEXT
            )
        """)

def add_task(task: Task) -> int:
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO tasks (title, priority, created_at) VALUES (?, ?, ?)",
            (task.title, task.priority, task.created_at)
        )
        return cur.lastrowid

def get_all_tasks(filter_done=None) -> list[Task]:
    query = "SELECT * FROM tasks"
    params = []
    if filter_done is not None:
        query += " WHERE done = ?"
        params.append(int(filter_done))
    with get_conn() as conn:
        rows = conn.execute(query, params).fetchall()
    return [Task(id=r["id"], title=r["title"], done=bool(r["done"]),
                 priority=r["priority"], created_at=r["created_at"]) for r in rows]

def complete_task(task_id: int) -> bool:
    with get_conn() as conn:
        cur = conn.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))
        return cur.rowcount > 0

def delete_task(task_id: int) -> bool:
    with get_conn() as conn:
        cur = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        return cur.rowcount > 0