"""Streamlit interface for the Data Cleaning Agent."""

import streamlit as st
import pandas as pd
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from data_cleaning_agent import LightweightDataCleaningAgent

load_dotenv()

st.title("🧹 Data Cleaning Agent")

# Upload file
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    # Load data
    df_raw = pd.read_csv(uploaded_file)

    # ---------- ORIGINAL DATA ----------
    st.subheader("Original Data")
    st.caption(f"{df_raw.shape[0]} rows × {df_raw.shape[1]} columns")
    st.dataframe(df_raw.head(), use_container_width=True)

    # ---------- DATA QUALITY CHECKS ----------
    st.subheader("Data Quality Checks")

    # Missing values
    total_missing = int(df_raw.isna().sum().sum())
    missing_counts = df_raw.isna().sum()
    missing_counts = missing_counts[missing_counts > 0]

    # Duplicate rows
    duplicate_count = int(df_raw.duplicated().sum())

    # Columns with >40% missing values
    high_missing = df_raw.isna().mean() > 0.4
    high_missing_cols = high_missing[high_missing].index.tolist()

    # Column name issues
    bad_cols = [
        col for col in df_raw.columns
        if (not col.islower()) or (" " in col)
    ]

    # Metrics row
    col1, col2, col3 = st.columns(3)

    col1.metric("Missing Values", total_missing)
    col2.metric("Duplicate Rows", duplicate_count)
    col3.metric("High-Missing Columns", len(high_missing_cols))

    # Details in expanders
    with st.expander("View missing values by column"):
        if missing_counts.empty:
            st.write("No missing values found.")
        else:
            for col, count in missing_counts.items():
                st.write(f"- `{col}`: {int(count)} missing")

    with st.expander("View columns with >40% missing"):
        if high_missing_cols:
            for col in high_missing_cols:
                st.write(f"- `{col}`")
        else:
            st.write("None")

    with st.expander("View column data types"):
        for col, dtype in df_raw.dtypes.items():
            st.write(f"- `{col}`: `{dtype}`")

    with st.expander("View columns needing standardization"):
        if bad_cols:
            for col in bad_cols:
                st.write(f"- `{col}`")
        else:
            st.write("None")


    
    # Clean button
    if st.button("Clean Data", type="primary"):
        with st.spinner("Cleaning..."):
            llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
            agent = LightweightDataCleaningAgent(model=llm, log=True)
            try:
                agent.invoke_agent(data_raw=df_raw)
                df_cleaned = agent.get_data_cleaned()
                st.success("Done!")
            except Exception as e:
                st.error("Cleaning failed. Review the error details and cleaning code below.")
                st.exception(e)
                st.stop()



            # ---------- CLEANING SUMMARY ----------
            st.subheader("Cleaning Summary")

            col1, col2, col3 = st.columns(3)

            # Before vs After metrics
            missing_before = int(df_raw.isna().sum().sum())
            missing_after = int(df_cleaned.isna().sum().sum())

            duplicates_before = int(df_raw.duplicated().sum())
            duplicates_after = int(df_cleaned.duplicated().sum())

            col1.metric("Missing Values", missing_after, delta=missing_after - missing_before)
            col2.metric("Duplicate Rows", duplicates_after, delta=duplicates_after - duplicates_before)
            col3.metric("Rows", df_cleaned.shape[0], delta=df_cleaned.shape[0] - df_raw.shape[0])

            # ---------- CLEANED DATA ----------
            st.subheader("Cleaned Data")
            st.caption(f"{df_cleaned.shape[0]} rows × {df_cleaned.shape[1]} columns")
            st.dataframe(df_cleaned.head(), use_container_width=True)
            
            # Download
            csv = df_cleaned.to_csv(index=False)
            st.download_button(
                "Download Cleaned Data",
                data=csv,
                file_name="cleaned_data.csv",
                mime="text/csv"
            )

            # CLEANING CODE
            with st.expander("View cleaning code"):
                try:
                    cleaning_code = agent.get_data_cleaner_function()
                    if cleaning_code:
                        st.code(cleaning_code, language="python")
                    else:
                        st.write("Cleaning code not available.")
                except Exception:
                    st.write("Error: Cleaning code not available.")