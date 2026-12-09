"""
main.py - FastAPI application entry point.
"""

from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from db import get_connection
from gemini_service import question_to_sql
from sql_validator import is_safe_select

app = FastAPI(title="Chat with MySQL")

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def home():
    """Serve the frontend page."""
    return FileResponse("static/index.html")


class AskRequest(BaseModel):
    """Request body for /ask: the user's plain English question."""
    question: str


@app.get("/health")
def health_check():
    """Check that the API is running and MySQL is reachable."""
    try:
        conn = get_connection()
        conn.close()
        return {"status": "ok", "database": "connected"}
    except Exception as e:
        return {"status": "error", "database": str(e)}


@app.post("/ask")
def ask(request: AskRequest):
    """Convert a question to SQL, validate it, run it, and return rows."""
    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    # 1. Ask Gemini for SQL
    try:
        sql = question_to_sql(question)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Gemini error: {e}")

    # 2. Never trust AI output: validate before running
    safe, reason = is_safe_select(sql)
    if not safe:
        raise HTTPException(status_code=400, detail=f"Unsafe SQL blocked: {reason}")

    # 3. Run on MySQL and return rows as a list of dictionaries
    conn = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(sql)
        rows = cursor.fetchall()
        cursor.close()
        return {"question": question, "sql": sql, "rows": rows}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Query failed: {e}")
    finally:
        if conn is not None:
            conn.close()