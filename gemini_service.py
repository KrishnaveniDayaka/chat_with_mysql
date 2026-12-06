
"""
gemini_service.py - Converts a plain English question into a MySQL query
using the Google Gemini API.
"""

import os
from datetime import date

from dotenv import load_dotenv
from google import genai

load_dotenv()

# The client reads the API key from .env (never hardcode it)
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Model name can be changed from .env without touching the code
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# Tell Gemini exactly what our database looks like
SCHEMA = """
Table products(product_id INT PK, product_name VARCHAR, category VARCHAR, price DECIMAL)
Table sales(sale_id INT PK, product_id INT FK -> products.product_id,
            quantity INT, city VARCHAR, sale_date DATE)
"""


def clean_sql(text: str) -> str:
    """Remove markdown code fences (```sql ... ```) that the model may add."""
    text = text.strip()
    if text.startswith("```"):
        lines = text.splitlines()
        lines = [line for line in lines if not line.strip().startswith("```")]
        text = "\n".join(lines)
    return text.strip().rstrip(";") + ";"


def question_to_sql(question: str) -> str:
    """Send the question + schema to Gemini and return a MySQL SELECT query."""
    prompt = f"""You are an expert MySQL query writer.
Today's date is {date.today()}.

Database schema:
{SCHEMA}

Rules:
- Return ONLY one MySQL SELECT query.
- No explanation, no markdown, no comments.
- Never use INSERT, UPDATE, DELETE, DROP, ALTER or TRUNCATE.
- Use only the tables and columns given in the schema.

Question: {question}
"""
    response = client.models.generate_content(model=MODEL, contents=prompt)
    return clean_sql(response.text)


if __name__ == "__main__":
    # Quick test: run `python gemini_service.py`
    q = "What are the top 5 products sold in Hyderabad last month?"
    print("Question:", q)
    print("SQL:", question_to_sql(q))