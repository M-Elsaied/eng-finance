"""
Engineering Finance Toolkit - Interactive Python Simulations
Main Streamlit Entry Point
"""

import streamlit as st
import numpy as np

st.set_page_config(
    page_title="Engineering Finance Toolkit",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0;
    }
    .subtitle {
        font-size: 1.2rem;
        color: #666;
        margin-top: 0;
    }
    .card {
        padding: 1.5rem;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
        margin-bottom: 1rem;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: bold;
        color: #667eea;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-header">💰 Engineering Finance Toolkit</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Master finance concepts through interactive calculations</p>', unsafe_allow_html=True)

st.markdown("---")

# Hero section with quick demo
col1, col2 = st.columns([1.2, 1])

with col1:
    st.markdown("### 🚀 Try it now!")
    st.markdown("See the power of compound interest in action:")

    demo_col1, demo_col2, demo_col3 = st.columns(3)
    with demo_col1:
        demo_principal = st.number_input("Invest today ($)", value=10000, step=1000, key="demo_p")
    with demo_col2:
        demo_rate = st.slider("Annual return (%)", 1, 20, 8, key="demo_r")
    with demo_col3:
        demo_years = st.slider("Years", 1, 40, 10, key="demo_y")

    # Calculate future value
    future_val = demo_principal * (1 + demo_rate/100) ** demo_years
    total_gain = future_val - demo_principal

    # Display results with metrics
    res_col1, res_col2, res_col3 = st.columns(3)
    with res_col1:
        st.metric("Future Value", f"${future_val:,.0f}", f"+${total_gain:,.0f}")
    with res_col2:
        st.metric("Total Return", f"{((future_val/demo_principal)-1)*100:.0f}%")
    with res_col3:
        st.metric("Money Multiplier", f"{future_val/demo_principal:.1f}x")

with col2:
    st.markdown("### 📊 What You Can Do")
    st.markdown("""
    - 📈 **Calculate** present & future values
    - 🔍 **Analyze** investments with NPV & IRR
    - 💳 **Build** loan amortization schedules
    - 📉 **Visualize** cash flow timelines
    - 🧮 **Compare** different scenarios instantly
    """)

    st.markdown("---")
    st.markdown("##### ⚡ Pro tip")
    st.info("All calculators update in real-time as you adjust inputs. Experiment freely!")

st.markdown("---")

# Available modules section
st.markdown("### 🧰 Available Modules")

module_col1, module_col2, module_col3 = st.columns(3)

with module_col1:
    st.markdown("""
    <div style="padding: 1.5rem; border-radius: 10px; border: 2px solid #667eea; background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);">
        <h4>📐 Math for Finance</h4>
        <p style="color: #666; font-size: 0.9rem;">Core time value of money concepts</p>
        <ul style="font-size: 0.85rem;">
            <li>Present & Future Value</li>
            <li>NPV & IRR Analysis</li>
            <li>Annuities & Perpetuities</li>
            <li>Loan Amortization</li>
            <li>XNPV/XIRR</li>
        </ul>
        <p style="color: #667eea; font-weight: bold;">✅ Available now</p>
    </div>
    """, unsafe_allow_html=True)

with module_col2:
    st.markdown("""
    <div style="padding: 1.5rem; border-radius: 10px; border: 2px solid #667eea; background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);">
        <h4>📚 Study Notes</h4>
        <p style="color: #666; font-size: 0.9rem;">Course notes & reference materials</p>
        <ul style="font-size: 0.85rem;">
            <li>Weekly lecture notes</li>
            <li>Formula cheatsheets</li>
            <li>Exam prep guides</li>
        </ul>
        <p style="color: #667eea; font-weight: bold;">✅ Available now</p>
    </div>
    """, unsafe_allow_html=True)

with module_col3:
    st.markdown("""
    <div style="padding: 1.5rem; border-radius: 10px; border: 2px solid #667eea; background: linear-gradient(135deg, #667eea15 0%, #764ba215 100%);">
        <h4>📊 DCF Analysis & WACC</h4>
        <p style="color: #666; font-size: 0.9rem;">Discounted cash flow valuation</p>
        <ul style="font-size: 0.85rem;">
            <li>WACC Calculator</li>
            <li>Beta Unlever/Relever</li>
            <li>DCF Model Builder</li>
            <li>Sensitivity Analysis</li>
        </ul>
        <p style="color: #667eea; font-weight: bold;">✅ Available now</p>
    </div>
    """, unsafe_allow_html=True)

# Second row of modules
st.markdown("")
module_col4, module_col5, module_col6 = st.columns(3)

with module_col4:
    st.markdown("""
    <div style="padding: 1.5rem; border-radius: 10px; border: 2px dashed #ccc; background: #f9f9f9;">
        <h4>📈 Bonds & Options</h4>
        <p style="color: #666; font-size: 0.9rem;">Fixed income & derivatives</p>
        <ul style="font-size: 0.85rem; color: #999;">
            <li>Bond Pricing & YTM</li>
            <li>Duration & Convexity</li>
            <li>Black-Scholes Model</li>
        </ul>
        <p style="color: #999; font-weight: bold;">🔜 Coming soon</p>
    </div>
    """, unsafe_allow_html=True)

with module_col5:
    st.markdown("""
    <div style="padding: 1.5rem; border-radius: 10px; border: 2px dashed #ccc; background: #f9f9f9;">
        <h4>💼 Financial Ratios</h4>
        <p style="color: #666; font-size: 0.9rem;">Ratio analysis & capital structure</p>
        <ul style="font-size: 0.85rem; color: #999;">
            <li>Liquidity Ratios</li>
            <li>Profitability Ratios</li>
            <li>DuPont Analysis</li>
        </ul>
        <p style="color: #999; font-weight: bold;">🔜 Coming soon</p>
    </div>
    """, unsafe_allow_html=True)

with module_col6:
    st.markdown("""
    <div style="padding: 1.5rem; border-radius: 10px; border: 2px dashed #ccc; background: #f9f9f9;">
        <h4>🏗️ Project Finance</h4>
        <p style="color: #666; font-size: 0.9rem;">SPV & project evaluation</p>
        <ul style="font-size: 0.85rem; color: #999;">
            <li>DSCR Calculator</li>
            <li>SPV Structure</li>
            <li>Risk Allocation</li>
        </ul>
        <p style="color: #999; font-weight: bold;">🔜 Coming soon</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Quick reference section (collapsible)
with st.expander("📚 Quick Reference: Input Conventions & Key Formulas"):
    ref_col1, ref_col2 = st.columns(2)

    with ref_col1:
        st.markdown("#### Input Conventions")
        st.markdown("""
        | Input | Format | Example |
        |-------|--------|---------|
        | Interest rates | Decimal | 10% → `0.10` |
        | Cash outflows | Negative | `-100000` |
        | Cash inflows | Positive | `25000` |
        | Time periods | Integer | `5` years |
        """)

    with ref_col2:
        st.markdown("#### Key Formulas")
        st.latex(r"PV = \frac{FV}{(1+r)^n}")
        st.latex(r"NPV = \sum_{t=0}^{n} \frac{CF_t}{(1+r)^t}")
        st.latex(r"PMT = PV \times \frac{r}{1-(1+r)^{-n}}")

# Sidebar
st.sidebar.markdown("## 🧭 Navigation")
st.sidebar.markdown("Select a module above to get started!")
st.sidebar.markdown("---")
st.sidebar.markdown("### 💡 Tips")
st.sidebar.markdown("""
- Results update live as you type
- Hover on charts for details
- Use tabs to switch calculators
- Download data with export buttons
""")
st.sidebar.markdown("---")
st.sidebar.markdown("##### Made with ❤️ and Python")
