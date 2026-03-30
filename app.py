import streamlit as st
import pandas as pd
from utils.data_profiler import show_data_profile
import os
from dotenv import load_dotenv
from utils.ai_insights import get_ai_insights
from utils.visualizations import show_visualizations
from utils.sql_generator import show_sql_queries

load_dotenv()
# --- Page Config ---
st.set_page_config(
    page_title="AI Data Analyst",
    page_icon="📊",
    layout="wide",
)

# --- Title ---
st.title("📊 AI-Powered Data Analyst Assistant")
st.markdown("Upload a dataset and let AI do the heavy lifting — insights, visualizations, and recommendations.")

# --- Sidebar: File Upload ---
with st.sidebar:
    st.header("Upload Your Data")
    uploaded_file = st.file_uploader(
        "Choose a CSV or Excel file",
        type=["csv", "xlsx", "xls"],
        help="Max file size: 200MB",
    )

# --- Main Area ---
if uploaded_file is not None:
    # Read the file into a DataFrame
    try:
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        # Store in session state so it persists across reruns
        st.session_state["df"] = df
        st.session_state["filename"] = uploaded_file.name

        # Show success + preview
        st.success(f"Loaded **{uploaded_file.name}** — {df.shape[0]:,} rows × {df.shape[1]} columns")

        st.subheader("Data Preview")
        st.dataframe(df.head(20), use_container_width=True)
        st.divider()
        show_data_profile(df)
        st.divider()
        st.subheader("🤖 AI-Powered Insights")

        if st.button("Generate AI Insights", type="primary"):
            api_key = os.getenv("ANTHROPIC_API_KEY")
            if not api_key:
                st.error("Missing API key. Add ANTHROPIC_API_KEY to your .env file.")
            else:
                with st.spinner("Claude is analyzing your data..."):
                    try:
                        insights = get_ai_insights(df, api_key)
                        st.session_state["insights"] = insights
                    except Exception as e:
                        st.error(f"API error: {e}")

        if "insights" in st.session_state:
            st.markdown(st.session_state["insights"])
        st.divider()
        show_visualizations(df)
        st.divider()
        show_sql_queries(df)
    except Exception as e:
        st.error(f"Error reading file: {e}")
else:
    st.info("👈 Upload a dataset from the sidebar to get started.")
