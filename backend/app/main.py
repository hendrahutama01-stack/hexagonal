from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import sqlite3
import uuid
import os
import datetime
from typing import Optional

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "tasks.db")

app = FastAPI(title="Agentic AI Backend Prototype")

# --- Database helpers ---

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id TEXT PRIMARY KEY,
        goal TEXT,
        url TEXT,
        status TEXT,
        created_at TEXT
    )
    """)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS extracts (
        id TEXT PRIMARY KEY,
        task_id TEXT,
        url TEXT,
        text_snippet TEXT,
        timestamp TEXT
    )
    """)
    conn.commit()
    conn.close()


init_db()

# --- Models ---
class TaskCreate(BaseModel):
    goal: str
    url: Optional[str] = None


class TaskStatus(BaseModel):
    id: str
    status: str
    goal: Optional[str] = None
    url: Optional[str] = None
    created_at: Optional[str] = None


class ExtractResult(BaseModel):
    id: Optional[str] = None
    task_id: str
    url: str
    text_snippet: str
    timestamp: Optional[str] = None


# --- Endpoints ---
@app.post('/task', response_model=TaskStatus)
def create_task(payload: TaskCreate):
    task_id = str(uuid.uuid4())
    now = datetime.datetime.utcnow().isoformat()
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO tasks (id, goal, url, status, created_at) VALUES (?, ?, ?, ?, ?)",
        (task_id, payload.goal, payload.url, 'pending', now),
    )
    conn.commit()
    conn.close()
    return TaskStatus(id=task_id, status='pending', goal=payload.goal, url=payload.url, created_at=now)


@app.get('/task/{task_id}', response_model=TaskStatus)
def get_task_status(task_id: str):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('SELECT id, goal, url, status, created_at FROM tasks WHERE id = ?', (task_id,))
    row = cur.fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail='task not found')
    return TaskStatus(id=row[0], goal=row[1], url=row[2], status=row[3], created_at=row[4])


@app.post('/extract')
def receive_extract(result: ExtractResult):
    extract_id = result.id or str(uuid.uuid4())
    ts = result.timestamp or datetime.datetime.utcnow().isoformat()
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    # store extract
    cur.execute(
        'INSERT INTO extracts (id, task_id, url, text_snippet, timestamp) VALUES (?, ?, ?, ?, ?)',
        (extract_id, result.task_id, result.url, result.text_snippet, ts),
    )
    # update task status
    cur.execute('UPDATE tasks SET status = ? WHERE id = ?', ('completed', result.task_id))
    conn.commit()
    conn.close()
    return {'status': 'ok', 'extract_id': extract_id}


@app.get('/')
def index():
    return {'status': 'agentic-backend', 'db_path': DB_PATH}
