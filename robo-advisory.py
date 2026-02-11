import streamlit as st
import numpy as np
import pandas as pd
from scipy.optimize import minimize

st.set_page_config(page_title="Robo Advisor", layout="wide")

# ==============================
# STUDENT DETAILS LEDGER HEADER
# ==============================
st.markdown("""
<div style="background-color:#0E1117;padding:12px;border-radius:8px">
    <h3 style="color:white;margin-bottom:0;">AI Robo Advisory System</h3>
    <p style="color:#A0A0A0;margin-top:4px;">
        Developed by: <b>Samarth Kapoor</b> | Roll No: <b>2310992202</b>
    </p>
</div>
""", unsafe_allow_html=True)

# =================================
# SIDEBAR NAVIGATION
# =================================
st.sidebar.title("🤖 Robo Advisor")
menu = st.sidebar.radio("Navigation", [
    "Client Profile",
    "Portfolio Optimization",
    "Rebalancing Monitor",
    "Tax Optimization"
])

st.sidebar.markdown("---")
st.sidebar.info("Educational FinTech Model")

# =================================
# CLIENT PROFILING
# =================================
if menu == "Client Profile":
    st.title("👤 Client Risk Profiling")

    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", 18, 70, 25)
        income = st.number_input("Annual Income (₹)", 100000, 5000000, 800000)

    with col2:
        horizon = st.slider("Investment Horizon (Years)", 1, 30, 10)
        risk_appetite = st.slider("Risk Appetite (1–5)", 1, 5, 3)

    def risk_profile(age, income, investment_horizon, risk_appetite):
        score = 0
        score += 3 if age < 35 else 2 if age < 50 else 1
        score += 3 if income > 1000000 else 2 if income > 500000 else 1
        score += 3 if investment_horizon > 10 else 2 if investment_horizon > 5 else 1
        score += risk_appetite
        return score

    risk_score = risk_profile(age, income, horizon, risk_appetite)
    st.metric("📊 Risk Score", risk_score)

# =================================
# PORTFOLIO OPTIMIZATION
# =================================
elif menu == "Portfolio Optimization":
    st.title("📈 Portfolio Construction (MPT)")

    assets = ["Equity", "Bonds", "Gold"]
    returns = pd.DataFrame({
        "Equity": np.random.normal(0.12, 0.20, 100),
        "Bonds": np.random.normal(0.06, 0.10, 100),
        "Gold": np.random.normal(0.08, 0.15, 100)
    })

    def optimize_portfolio(returns):
        cov_matrix = returns.cov()
        num_assets = len(returns.columns)

        def volatility(weights):
            return np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))

        constraints = ({'type': 'eq', 'fun': lambda x: np.sum(x) - 1})
        bounds = tuple((0, 1) for _ in range(num_assets))
        initial_weights = num_assets * [1. / num_assets]

        result = minimize(volatility, initial_weights,
                          method='SLSQP', bounds=bounds, constraints=constraints)
        return pd.Series(result.x, index=assets)

    weights = optimize_portfolio(returns)

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Optimized Weights")
        st.write(weights)

    with col2:
        st.subheader("Allocation Chart")
        st.bar_chart(weights)

# =================================
# REBALANCING
# =================================
elif menu == "Rebalancing Monitor":
    st.title("🔄 Portfolio Rebalancing")

    assets = ["Equity", "Bonds", "Gold"]
    target_weights = pd.Series([0.4, 0.3, 0.3], index=assets)
    current_weights = target_weights + np.random.normal(0, 0.06, len(assets))

    def rebalance(current, target, threshold=0.05):
        drift = current - target
        return drift[abs(drift) > threshold]

    drift_assets = rebalance(current_weights, target_weights)

    st.write("### Current Weights")
    st.write(current_weights)

    st.write("### Target Weights")
    st.write(target_weights)

    if len(drift_assets) > 0:
        st.error("⚠ Rebalancing Required")
        st.write(drift_assets)
    else:
        st.success("Portfolio is Balanced")

# =================================
# TAX OPTIMIZATION
# =================================
elif menu == "Tax Optimization":
    st.title("💰 Tax-Loss Harvesting")

    portfolio_prices = {
        "Equity": [100, 90],
        "Bonds": [100, 105],
        "Gold": [100, 95]
    }

    def tax_loss_harvesting(prices):
        losses = {}
        for asset, price in prices.items():
            if price[-1] < price[0]:
                losses[asset] = price[0] - price[-1]
        return losses

    losses = tax_loss_harvesting(portfolio_prices)

    if losses:
        st.error("Loss Harvesting Opportunities")
        st.write(losses)
    else:
        st.success("No Tax Loss Opportunities")

# ==============================
# FOOTER LEDGER
# ==============================
st.markdown("---")
st.caption("FinTech Robo-Advisory Academic Project | Samarth Kapoor | Roll No: 2310992202")