
import streamlit as st
import sqlite3
import pandas as pd
import urllib.request
import json
import re
from pathlib import Path

# Project configuration
DB_PATH = Path(__file__).parent / "students.db"
MODEL = "qwen2.5:0.5b"
OLLAMA_URL = "http://localhost:11434/api/generate"

st.set_page_config(
    page_title="Natural Language to SQL",
    page_icon="💡",
    layout="wide"
)

st.title("Natural Language to SQL")
st.write("Ask questions about your database in simple English. AI will generate and execute SQL.")

# Read database schema
def get_schema():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    )
    tables = cursor.fetchall()

    schema = ""

    for (table,) in tables:
        cursor.execute(f"PRAGMA table_info('{table}')")
        columns = cursor.fetchall()

        schema += f"\nTable: {table}\n"
        schema += "Columns: " + ", ".join(
            f"{col[1]} ({col[2]})" for col in columns
        )

    connection.close()
    return schema


# Generate SQL using Ollama AI
def generate_sql(question, schema):
    prompt = f"""
You are an expert SQLite SQL query generator.

Database schema:
{schema}

User question:
{question}

Instructions:
1. Generate one valid SQLite SELECT query.
2. Use only tables and columns in the schema.
3. Never generate INSERT, UPDATE, DELETE, DROP, ALTER or CREATE.
4. Return ONLY the SQL query.
5. Do not include explanations or markdown.

SQL:
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    with urllib.request.urlopen(request, timeout=120) as response:
        result = json.loads(response.read().decode("utf-8"))

    sql = result["response"].strip()

    # Remove markdown code fences if AI adds them
    sql = re.sub(r"^```(?:sql)?\s*", "", sql, flags=re.IGNORECASE)
    sql = re.sub(r"\s*```$", "", sql).strip()

    return sql


# Execute only read-only SQL
def execute_sql(sql):
    if not re.match(r"^(SELECT|WITH)\b", sql, re.IGNORECASE):
        raise ValueError("Only SELECT queries are allowed.")

    connection = sqlite3.connect(
        f"file:{DB_PATH.as_posix()}?mode=ro",
        uri=True
    )

    try:
        connection.execute("PRAGMA query_only = ON")
        dataframe = pd.read_sql_query(sql, connection)
        return dataframe
    finally:
        connection.close()


# User interface
st.subheader("Ask your database")

question = st.text_area(
    "Enter your question:",
    placeholder="Example: Show all students in CSE department",
    height=100
)

if st.button("Generate SQL and Run", type="primary"):
    if not question.strip():
        st.warning("Please enter a question.")
    elif not DB_PATH.exists():
        st.error("students.db not found. Check your project folder.")
    else:
        try:
            with st.spinner("AI is generating your SQL query..."):
                schema = get_schema()
                sql = generate_sql(question, schema)

            st.subheader("AI Generated SQL")
            st.code(sql, language="sql")

            with st.spinner("Executing SQL query..."):
                results = execute_sql(sql)

            st.subheader("Query Results")
            st.dataframe(results, use_container_width=True)

            st.success(f"Query executed successfully! {len(results)} records found.")

        except Exception as error:
            st.error(f"Error: {error}")

st.divider()

st.subheader("Try these example questions")

examples = [
    "Show all students",
    "Show students from CSE department",
    "Find the student with the highest marks",
    "Calculate the average marks",
    "Count students in each department"
]

for example in examples:
    st.write("• " + example)

st.caption("Powered by Python, Streamlit, SQLite and Ollama (Qwen 2.5)")
