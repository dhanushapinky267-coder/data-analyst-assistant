import anthropic
import pandas as pd
import streamlit as st


def _build_dataset_summary(df: pd.DataFrame) -> str:
    """Build a concise text summary of the dataset for the AI prompt."""
    summary_parts = [
        f"Dataset: {df.shape[0]:,} rows × {df.shape[1]} columns",
        f"\nColumn names and types:\n{df.dtypes.to_string()}",
        f"\nBasic statistics:\n{df.describe(include='all').to_string()}",
        f"\nMissing values:\n{df.isnull().sum().to_string()}",
        f"\nSample rows (first 5):\n{df.head().to_string()}",
    ]
    return "\n".join(summary_parts)


def get_ai_insights(df: pd.DataFrame, api_key: str) -> str:
    """Send dataset summary to Claude and return AI-generated insights."""
    client = anthropic.Anthropic(api_key=api_key)

    dataset_summary = _build_dataset_summary(df)

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1500,
        messages=[
            {
                "role": "user",
                "content": f"""You are a senior data analyst. Analyze this dataset and provide:

1. **Key Observations** — What stands out about this data?
2. **Data Quality Issues** — Missing values, anomalies, or concerns
3. **Interesting Patterns** — Trends or correlations you notice
4. **Business Recommendations** — Actionable next steps based on the data

Keep your analysis concise and insightful. Use bullet points.

DATASET SUMMARY:
{dataset_summary}""",
            }
        ],
    )

    return message.content[0].text
