# Natural-Language-to-SQL
AI-powered application that converts natural language questions into SQL queries using Ollama and SQLite.
# AI-Powered Natural Language to SQL

An AI-powered application that converts everyday English questions into SQL queries using Qwen 2.5 and executes them on an SQLite database.

## Features
- Convert natural language into SQL queries.
- Generate SQL using a local AI model through Ollama.
- Execute queries on SQLite.
- Display results in an interactive Streamlit interface.
- Read-only query execution.

## Technologies Used
- Python
- Ollama – Qwen 2.5 (0.5B)
- SQLite
- Streamlit
- Pandas

## How It Works

1. User enters a question in English.
2. Qwen AI generates the SQL query.
3. Python validates and executes the query.
4. Results are displayed in a table.

## Project Structure

```text
Natural-Language-to-SQL/
├── app.py
├── create_db.py
├── test_sql.py
├── students.db
├── requirements.txt
└── .gitignore
```

## Installation & Usage

**1. Install dependencies**

```bash
pip install -r requirements.txt
```

**2. Download the AI model**

```bash
ollama run qwen2.5:0.5b
```

**3. Start the application**

```bash
streamlit run app.py
```

Open: `http://localhost:8501`

## Example Questions

- Show all students.
- Show students from CSE department.
- Find the student with highest marks.
- Count students in each department.

## AI Engineer

**Shaik Mohammad Jakeer**

GitHub: [shaikmohammadjakeer](https://github.com/shaikmohammadjakeer)
