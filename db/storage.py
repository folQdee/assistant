import sqlite3

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        task TEXT NOT NULL,
        priority TEXT
    )
""")


conn.commit()

user_memory = {}

def get_user_history(user_id):
    return user_memory.setdefault(user_id, [])

def add_user_message(user_id, role, content):
    get_user_history(user_id).append({"role": role, "content": content})


def add_task_db(user_id: int, task: str, priority: str):
    cursor.execute(
        "INSERT INTO tasks (user_id, task, priority) VALUES (?, ?, ?)",
        (user_id, task, priority)
    )
    conn.commit()

def get_tasks(user_id: int):
    cursor.execute("SELECT id, task, priority FROM tasks WHERE user_id = ?", (user_id,))
    return cursor.fetchall()


def delete_task(task_id: int):
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()