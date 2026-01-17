# EDA Analysis App

A Streamlit-based Exploratory Data Analysis application.

## Features
- **Upload**: CSV and Excel file support.
- **Overview**: Basic dataset statistics and missing values.
- **Univariate Analysis**: Histograms and Box plots.
- **Bivariate Analysis**: Scatter plots, Line charts, and Correlation heatmaps.
- **Export**: Interactive Plotly charts with PNG download capability.

## Setup

1. **Environment Setup**:
   The project is configured to use a virtual environment `.venv`.
   
   ```powershell
   # If not already active
   .\.venv\Scripts\Activate.ps1
   ```

2. **Dependencies**:
   Dependencies are listed in `requirements.txt`.
   
   ```powershell
   pip install -r requirements.txt
   ```

3. **Running the App**:
   
   ```powershell
   python run_app.py
   # Or better:
   .\.venv\Scripts\python.exe run_app.py
   ```

## Note on Git
The project was initialized for Git, but the `git` command was not reachable in the current environment. Please ensure Git is installed and in your PATH to push to GitHub.
