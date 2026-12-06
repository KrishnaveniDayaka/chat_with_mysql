
import os 
import mysql.connector
from dotenv import load_dotenv
load_dotenv()

def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT",3306)),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORd"),
        database=os.getenv("DB_NAME"),
    )

if __name__=="__main__":
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM SALES")
    count=cursor.fetchone()[0]
    print(f"Connected successfully rows in sales table:{count}")
    cursor.close()
    conn.close()