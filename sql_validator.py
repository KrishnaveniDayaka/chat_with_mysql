
"""
sql_validator.py - Safety check for AI-generated SQL.
The LLM output is never trusted: we allow only a single read-only SELECT.
"""

import re

# Words that must never appear in a query we run
FORBIDDEN_KEYWORDS = [
    "insert", "update", "delete", "drop", "alter", "truncate",
    "create", "replace", "grant", "revoke", "rename", "call",
    "into outfile", "load_file", "sleep",
]


def is_safe_select(sql: str) -> tuple[bool, str]:
    """Return (True, "") if the SQL is a safe single SELECT, else (False, reason)."""
    cleaned = sql.strip().rstrip(";").strip()
    lowered = cleaned.lower()

    # 1. Must start with SELECT
    if not lowered.startswith("select"):
        return False, "Only SELECT queries are allowed."

    # 2. Only one statement (blocks "SELECT 1; DROP TABLE sales")
    if ";" in cleaned:
        return False, "Multiple statements are not allowed."

    # 3. No SQL comments (often used to hide malicious parts)
    if "--" in cleaned or "/*" in cleaned or "#" in cleaned:
        return False, "SQL comments are not allowed."

    # 4. No forbidden keywords (whole-word match)
    for word in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{re.escape(word)}\b", lowered):
            return False, f"Forbidden keyword found: {word}"

    return True, ""


if __name__ == "__main__":
    # Quick tests: run `python sql_validator.py`
    tests = [
        "SELECT * FROM sales;",
        "DROP TABLE sales;",
        "SELECT 1; DELETE FROM sales;",
        "SELECT * FROM sales -- hide",
        "UPDATE sales SET quantity = 0;",
    ]
    for t in tests:
        print(is_safe_select(t), "<-", t)