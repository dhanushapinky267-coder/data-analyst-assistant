import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st


def show_visualizations(df: pd.DataFrame):
    """Auto-generate visualizations based on column types."""

    st.subheader("📊 Automated Visualizations")

    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    categorical_cols = df.select_dtypes(include="object").columns.tolist()

    # --- Correlation Heatmap ---
    if len(numeric_cols) >= 2:
        st.markdown("#### Correlation Heatmap")
        fig, ax = plt.subplots(figsize=(10, 6))
        correlation = df[numeric_cols].corr()
        sns.heatmap(
            correlation,
            annot=True,
            cmap="coolwarm",
            center=0,
            fmt=".2f",
            ax=ax,
        )
        ax.set_title("Feature Correlations")
        plt.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

    # --- Numeric Distributions ---
    if numeric_cols:
        st.markdown("#### Numeric Distributions")
        # Show up to 4 numeric columns
        selected_numeric = numeric_cols[:4]
        cols = st.columns(min(len(selected_numeric), 2))

        for i, col_name in enumerate(selected_numeric):
            with cols[i % 2]:
                fig, ax = plt.subplots(figsize=(6, 4))
                df[col_name].dropna().hist(bins=30, ax=ax, color="#4C78A8", edgecolor="white")
                ax.set_title(f"Distribution of {col_name}")
                ax.set_xlabel(col_name)
                ax.set_ylabel("Count")
                plt.tight_layout()
                st.pyplot(fig)
                plt.close(fig)

    # --- Top Categories ---
    if categorical_cols:
        st.markdown("#### Top Categories")
        # Pick columns with reasonable cardinality (2-50 unique values)
        good_cats = [c for c in categorical_cols if 2 <= df[c].nunique() <= 50]
        selected_cats = good_cats[:4]

        if selected_cats:
            cols = st.columns(min(len(selected_cats), 2))
            for i, col_name in enumerate(selected_cats):
                with cols[i % 2]:
                    fig, ax = plt.subplots(figsize=(6, 4))
                    top_values = df[col_name].value_counts().head(10)
                    sns.barplot(
                        x=top_values.values,
                        y=top_values.index,
                        ax=ax,
                        palette="viridis",
                    )
                    ax.set_title(f"Top {col_name}")
                    ax.set_xlabel("Count")
                    plt.tight_layout()
                    st.pyplot(fig)
                    plt.close(fig)
        else:
            st.caption("No categorical columns with suitable cardinality (2-50 unique values).")
