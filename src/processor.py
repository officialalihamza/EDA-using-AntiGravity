import pandas as pd
import numpy as np

def get_columns_by_type(df):
    """
    Separate numeric and categorical columns.
    """
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    datetime_cols = df.select_dtypes(include=['datetime', 'datetimetz']).columns.tolist()
    
    return {
        "numeric": numeric_cols,
        "categorical": categorical_cols,
        "datetime": datetime_cols
    }

def get_summary_statistics(df):
    """
    Return descriptive statistics.
    """
    return df.describe(include='all').transpose()

def get_missing_values(df):
    """
    Return missing value stats.
    """
    missing = df.isnull().sum()
    missing_percent = (df.isnull().sum() / len(df)) * 100
    df_missing = pd.DataFrame({'Missing Values': missing, 'Percentage': missing_percent})
    return df_missing[df_missing['Missing Values'] > 0].sort_values(by='Percentage', ascending=False)
