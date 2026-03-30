# AI-Powered Data Analyst Assistant

An intelligent data analysis tool built with Streamlit and Claude AI. Upload any CSV or Excel dataset and get instant profiling, AI insights, visualizations, and SQL queries.

## Features

- **Auto Profiling** — Column types, missing values, duplicates, and statistics
- **AI Insights** — Claude analyzes your data and provides patterns, quality issues, and recommendations
- **Smart Visualizations** — Correlation heatmaps, distributions, and category breakdowns
- **SQL Generator** — Ready-to-use queries tailored to your dataset

## Tech Stack

- Python, Streamlit, Pandas, Matplotlib, Seaborn, Claude API (Anthropic)

## Setup

1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file with your API key: `ANTHROPIC_API_KEY=your-key`
4. Run: `streamlit run app.py`
