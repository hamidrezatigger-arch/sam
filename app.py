import streamlit as st
import pandas as pd
import numpy as np

# Set page configuration
st.set_page_config(page_title="Sample Streamlit App", page_icon="📊", layout="wide")

# Title
st.title("Sample Streamlit Dashboard")

# Sidebar
st.sidebar.header("Controls")
sample_size = st.sidebar.slider("Sample Size", 10, 100, 50)

# Main content
st.header("Random Data Visualization")

# Generate sample data
data = pd.DataFrame({
    'X': np.random.randn(sample_size),
    'Y': np.random.randn(sample_size)
})

# Display data
st.subheader("Sample Data")
st.write(data)

# Basic visualization
st.subheader("Scatter Plot")
st.scatter_chart(data)

# Display some statistics
st.subheader("Basic Statistics")
st.write(data.describe())

# Footer
st.markdown("---")
st.markdown("Created with Streamlit | Sample Project for GitHub")