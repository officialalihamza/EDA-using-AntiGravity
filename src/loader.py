import pandas as pd
import streamlit as st

@st.cache_data
def load_data(file):
    """
    Load data from a CSV or Excel file.
    """
    try:
        if file.name.endswith('.csv'):
            df = pd.read_csv(file)
        elif file.name.endswith('.xlsx') or file.name.endswith('.xls'):
            df = pd.read_excel(file)
        else:
            return None
        return df
    except Exception as e:
        st.error(f"Error loading file: {e}")
        return None
