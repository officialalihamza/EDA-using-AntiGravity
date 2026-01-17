import streamlit as st
import pandas as pd
from src.loader import load_data
from src.processor import get_columns_by_type, get_summary_statistics, get_missing_values
from src.visualizer import plot_histogram, plot_box, plot_scatter, plot_line, plot_correlation_heatmap

# Page Configuration
st.set_page_config(
    page_title="EDA Analysis App",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    h1, h2, h3 {
        color: #2c3e50;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 5px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #45a049;
    }
</style>
""", unsafe_allow_html=True)

def main():
    st.title("📊 Advanced EDA Analysis App")
    st.markdown("Upload your dataset (CSV, Excel) to start exploring patterns and insights.")

    # Sidebar
    with st.sidebar:
        st.header("Upload Data")
        uploaded_file = st.file_uploader("Choose a file", type=['csv', 'xlsx', 'xls'])
        
        st.markdown("---")
        st.markdown("### Navigation")
        options = ["Overview", "Univariate Analysis", "Bivariate Analysis", "Advanced Charts"]
        selection = st.radio("Go to", options)

    # Main Content
    if uploaded_file is not None:
        df = load_data(uploaded_file)
        
        if df is not None:
            col_types = get_columns_by_type(df)
            numeric_cols = col_types["numeric"]
            categorical_cols = col_types["categorical"]
            datetime_cols = col_types["datetime"]

            if selection == "Overview":
                st.subheader("Dataset Overview")
                col1, col2, col3 = st.columns(3)
                col1.metric("Rows", df.shape[0])
                col2.metric("Columns", df.shape[1])
                col3.metric("Missing Values", df.isnull().sum().sum())
                
                st.markdown("### Preview")
                st.dataframe(df.head(), use_container_width=True)
                
                st.markdown("### Data Info")
                buffer = pd.DataFrame(df.dtypes, columns=['Data Type']).astype(str)
                st.dataframe(buffer, use_container_width=True)
                
                st.markdown("### Summary Statistics")
                st.dataframe(get_summary_statistics(df), use_container_width=True)

                st.markdown("### Missing Values")
                missing_df = get_missing_values(df)
                if not missing_df.empty:
                    st.dataframe(missing_df, use_container_width=True)
                else:
                    st.success("No missing values found!")

            elif selection == "Univariate Analysis":
                st.subheader("Univariate Analysis")
                st.info("Explore the distribution of individual columns.")
                
                col_to_analyze = st.selectbox("Select Column to Analyze", df.columns)
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("#### Histogram")
                    bins = st.slider("Number of Bins", 5, 100, 20)
                    color_option = st.selectbox("Color by (Optional)", [None] + categorical_cols, key='hist_color')
                    fig_hist = plot_histogram(df, col_to_analyze, color=color_option, bins=bins)
                    st.plotly_chart(fig_hist, use_container_width=True)
                
                with col2:
                    if col_to_analyze in numeric_cols:
                        st.markdown("#### Box Plot")
                        fig_box = plot_box(df, col_to_analyze, color=color_option)
                        st.plotly_chart(fig_box, use_container_width=True)
                    else:
                        st.info("Box plot is only available for numeric columns.")

            elif selection == "Bivariate Analysis":
                st.subheader("Bivariate Analysis")
                st.info("Explore relationships between two variables.")
                
                type_plot = st.radio("Plot Type", ["Scatter Plot", "Line Plot", "Correlation Heatmap"], horizontal=True)
                
                if type_plot == "Scatter Plot":
                    col1, col2, col3 = st.columns(3)
                    x_col = col1.selectbox("X Axis", numeric_cols)
                    y_col = col2.selectbox("Y Axis", numeric_cols, index=1 if len(numeric_cols) > 1 else 0)
                    color_col = col3.selectbox("Color (hue)", [None] + categorical_cols)
                    
                    if x_col and y_col:
                        fig = plot_scatter(df, x_col, y_col, color=color_col)
                        st.plotly_chart(fig, use_container_width=True)
                        
                elif type_plot == "Line Plot":
                    # Smart default for X axis (datetime or numeric)
                    default_x = datetime_cols[0] if datetime_cols else (numeric_cols[0] if numeric_cols else df.columns[0])
                    x_col = st.selectbox("X Axis (Time/Sequence)", df.columns, index=df.columns.get_loc(default_x))
                    y_col = st.selectbox("Y Axis (Value)", numeric_cols)
                    color_col = st.selectbox("Color (Group)", [None] + categorical_cols, key='line_color')
                    
                    if x_col and y_col:
                        fig = plot_line(df, x_col, y_col, color=color_col)
                        st.plotly_chart(fig, use_container_width=True)

                elif type_plot == "Correlation Heatmap":
                    fig = plot_correlation_heatmap(df)
                    st.plotly_chart(fig, use_container_width=True)

            elif selection == "Advanced Charts":
                st.subheader("Advanced Charts")
                st.write("3D Scatter plots and other advanced visualizations can be added here.")
                
                if len(numeric_cols) >= 3:
                    st.markdown("### 3D Scatter Plot")
                    x = st.selectbox("X Axis", numeric_cols, key='3d_x')
                    y = st.selectbox("Y Axis", numeric_cols, key='3d_y', index=1)
                    z = st.selectbox("Z Axis", numeric_cols, key='3d_z', index=2)
                    color = st.selectbox("Color", [None] + categorical_cols, key='3d_color')
                    
                    import plotly.express as px
                    fig = px.scatter_3d(df, x=x, y=y, z=z, color=color, template="plotly_white")
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("Need at least 3 numeric columns for 3D Scatter.")
    else:
        st.info("Please upload a file from the sidebar to begin analysis.")

if __name__ == "__main__":
    main()
