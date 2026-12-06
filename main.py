
from fastapi import FastAPI
from db import get_connection

app=FastAPI(title="Chat with mysql")

@app.get("/health")
def health_check():
    try:
        conn=get_connection()
        conn.close()
        return{"status": "ok","database": "connected"}
    except Exception as e:
        return {"Status": "error","database":str(e)}