import pandas as pd
import streamlit as st
from core.data_loader import load_data,DataLoaderError
from analysis.data_classifier import column_table,summarize

st.set_page_config(page_title="AI Analysis Toolkit", layout="wide")
st.title("AI Data Science Toolkit")

uploaded_file = st.file_uploader("Upload your CSV", type="csv")

if uploaded_file is not None:
    try:
        df = load_data(uploaded_file)
        st.subheader("Preview")
        st.dataframe(df.head())
        st.subheader("Column details")
        st.dataframe(column_table(df))
        st.subheader("Type summary")
        st.dataframe(summarize(df))
    except DataLoaderError as e:
        st.error(f"Unable to load dataset: {e}")

    except Exception as e:
        st.error(f"Unexpected error: {e}")
else:
    st.write("Inserted CSV is empty")
