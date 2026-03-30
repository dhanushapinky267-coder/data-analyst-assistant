import pandas as pd
import streamlit as st


def show_data_profile(df: pd.DataFrame):
    """Display an automatic profile of the uploaded dataset."""

    st.subheader("📋 Dataset Profile")

    # --- Row 1: High-level metrics ---
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Rows", f"{df.shape[0]:,}")
    col2.metric("Columns", f"{df.shape[1]}")
    col3.metric("Duplicates", f"{df.duplicated().sum():,}")
    col4.metric("Missing Values", f"{df.isnull().sum().sum():,}")

    # --- Row 2: Column details ---
    st.markdown("#### Column Details")

    # Build a summary table about each column
    profile_records = []
    for col in df.columns:
        profile_records.append({
            "Column": col,
            "Type": str(df[col].dtype),
            "Non-Null": f"{df[col].notna().sum():,}",
            "Missing": f"{df[col].isnull().sum():,}",
            "Missing %": f"{df[col].isnull().mean() * 100:.1f}%",
            "Unique": f"{df[col].nunique():,}",
            "Sample Value": str(df[col].dropna().iloc[0]) if df[col].notna().any() else "N/A",
        })

    profile_df = pd.DataFrame(profile_records)
    st.dataframe(profile_df, use_container_width=True, hide_index=True)

    # --- Row 3: Numeric vs Categorical breakdown ---
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    categorical_cols = df.select_dtypes(exclude="number").columns.tolist()

    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown(f"**Numeric Columns** ({len(numeric_cols)})")
        if numeric_cols:
            st.dataframe(
                df[numeric_cols].describe().round(2),
                use_container_width=True,
            )
        else:
            st.caption("No numeric columns found.")

    with col_right:
        st.markdown(f"**Categorical Columns** ({len(categorical_cols)})")
        if categorical_cols:
            cat_summary = []
            for col in categorical_cols:
                top = df[col].mode().iloc[0] if not df[col].mode().empty else "N/A"
                cat_summary.append({
                    "Column": col,
                    "Unique": df[col].nunique(),
                    "Top Value": str(top),
                    "Frequency": f"{(df[col] == top).sum():,}",
                })
            st.dataframe(
                pd.DataFrame(cat_summary),
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.caption("No categorical columns found.")
