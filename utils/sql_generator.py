import pandas as pd
import streamlit as st


def _generate_queries(df: pd.DataFrame, table_name: str) -> list[dict]:
    """Generate useful SQL queries based on dataset structure."""

    queries = []
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    categorical_cols = df.select_dtypes(include="object").columns.tolist()

    # 1. Basic overview
    queries.append({
        "title": "Preview Data",
        "description": "Quick look at the first rows",
        "sql": f"SELECT *\nFROM {table_name}\nLIMIT 10;",
    })

    # 2. Row count
    queries.append({
        "title": "Total Row Count",
        "description": "Count all records in the table",
        "sql": f"SELECT COUNT(*) AS total_rows\nFROM {table_name};",
    })

    # 3. Missing value check
    if df.isnull().sum().sum() > 0:
        null_cols = df.columns[df.isnull().any()].tolist()
        null_checks = ",\n    ".join(
            [f"SUM(CASE WHEN {col} IS NULL THEN 1 ELSE 0 END) AS {col}_nulls" for col in null_cols[:5]]
        )
        queries.append({
            "title": "Missing Value Audit",
            "description": "Count NULLs in columns with missing data",
            "sql": f"SELECT\n    {null_checks}\nFROM {table_name};",
        })

    # 4. Group by categorical
    if categorical_cols:
        col = categorical_cols[0]
        queries.append({
            "title": f"Distribution by {col}",
            "description": f"Count records grouped by {col}",
            "sql": f"SELECT\n    {col},\n    COUNT(*) AS count\nFROM {table_name}\nGROUP BY {col}\nORDER BY count DESC\nLIMIT 15;",
        })

    # 5. Numeric aggregations
    if numeric_cols:
        col = numeric_cols[0]
        queries.append({
            "title": f"Statistics for {col}",
            "description": f"Key metrics for {col}",
            "sql": f"SELECT\n    MIN({col}) AS min_val,\n    MAX({col}) AS max_val,\n    AVG({col}) AS avg_val,\n    COUNT(DISTINCT {col}) AS unique_count\nFROM {table_name};",
        })

    # 6. Cross-tab if both types exist
    if categorical_cols and numeric_cols:
        cat = categorical_cols[0]
        num = numeric_cols[0]
        queries.append({
            "title": f"Average {num} by {cat}",
            "description": f"Compare {num} across different {cat} values",
            "sql": f"SELECT\n    {cat},\n    AVG({num}) AS avg_{num},\n    COUNT(*) AS count\nFROM {table_name}\nGROUP BY {cat}\nORDER BY avg_{num} DESC\nLIMIT 10;",
        })

    return queries


def show_sql_queries(df: pd.DataFrame):
    """Display suggested SQL queries in the Streamlit app."""

    st.subheader("🔍 Suggested SQL Queries")
    st.caption("Ready-to-use queries based on your dataset structure.")

    # Clean table name from filename
    filename = st.session_state.get("filename", "my_table")
    table_name = filename.rsplit(".", 1)[0].lower().replace(" ", "_").replace("-", "_")

    queries = _generate_queries(df, table_name)

    for q in queries:
        with st.expander(f"📌 {q['title']}"):
            st.markdown(q["description"])
            st.code(q["sql"], language="sql")
