import streamlit as st
import yfinance as yf
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import t

# Page Config
st.set_page_config(page_title="Monte Carlo Risk Engine", layout="wide")

st.title("Monte Carlo Risk Engine (Student's t)")

# 1. Sidebar Inputs
symbol = st.sidebar.text_input("Ticker Symbol", value="NDX")
days_ahead = st.sidebar.slider("Days to Simulate", 30, 365, value=252)
stress_test = st.sidebar.checkbox("Activate Bear Market Stress Test?", value=False)

# 2. Get Data
data = yf.download(symbol, period="5y")['Close']
returns = np.log(data / data.shift(1)).dropna()
current_price = data.iloc[-1]

# 3. Logic (Copy your Monte Carlo Function Here)
# IMPORTANT: Instead of plt.show(), use st.pyplot(fig)
if st.button("Run Simulation"):
    
    # ... (Your Fit Logic) ...
    # ... (Your Scenario Logic) ...
    
    # Plotting for Streamlit
    fig, ax = plt.subplots(1, 2, figsize=(15, 6))
    
    # Plot Path (Left)
    ax[0].plot(price_paths[:, :100], alpha=0.1, color='blue')
    ax[0].set_title(f"Monte Carlo Paths ({symbol})")
    
    # Plot Histogram (Right)
    ax[1].hist(final_values, bins=50, color='skyblue', edgecolor='black')
    ax[1].axvline(x=10000, color='green', label='Break Even')
    ax[1].set_title("Terminal Wealth Distribution")
    
    # Render
    st.pyplot(fig)
    
    # Display Metrics
    st.write(f"**Projected VaR (95%):** ${mc_var_95:,.2f}")