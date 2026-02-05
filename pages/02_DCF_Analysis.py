"""
DCF Analysis & Cost of Capital - Week 3 Module
Interactive WACC calculator, beta analysis, and DCF valuation
Based on the Eaton Hydraulics case
"""

import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="DCF Analysis", layout="wide")

# =============================================================================
# HEADER
# =============================================================================
st.markdown("""
<h1 style="text-align: center;">📊 DCF Analysis & Cost of Capital</h1>
<p style="text-align: center; color: #666; font-size: 1.1rem;">
    Master WACC, beta analysis, and DCF valuation through the Eaton Hydraulics case
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# =============================================================================
# DATA FROM EXCEL (Eaton Case)
# =============================================================================

# Capital Markets Data (Exhibit 6)
TREASURY_YIELDS = {
    "1-month": 0.0148,
    "3-month": 0.0155,
    "1-year": 0.0159,
    "5-year": 0.0169,
    "10-year": 0.0192,
    "20-year": 0.0225,
    "30-year": 0.0239
}

CREDIT_SPREADS = {
    "AAA": 0.0052,
    "AA": 0.0053,
    "A": 0.0076,
    "BBB": 0.0129,
    "BB": 0.0202,
    "B": 0.0356,
    "CCC": 0.1008
}

DEBT_BETAS = {
    "AAA": 0.04,
    "AA": 0.05,
    "A": 0.05,
    "BBB": 0.10,
    "BB": 0.24,
    "B": 0.31,
    "CCC": 0.43
}

# Comparable Companies (Exhibit 8A)
COMPARABLES = {
    "Eaton Corp": {"beta": 1.0939, "d_v": 0.18033, "rating": "A-", "description": "Diversified industrial"},
    "Parker Hannifin": {"beta": 1.42081, "d_v": 0.165242, "rating": "BBB", "description": "Motion & control technologies"},
    "Helios Technologies": {"beta": 1.72337, "d_v": 0.176036, "rating": "NR", "description": "~80% hydraulics (best comparable)"},
    "Enerpac Tool Group": {"beta": 1.51274, "d_v": 0.164434, "rating": "BB", "description": "Hydraulic tools & equipment"},
    "Caterpillar": {"beta": 1.51795, "d_v": 0.27538, "rating": "A", "description": "Construction & mining equipment"},
}

# DCF Model Assumptions (Exhibit 5)
DCF_DEFAULTS = {
    "base_revenue": 2202,  # Hydraulics revenue excl. Filtration & Grips ($M)
    "revenue_growth": 0.02,
    "ebit_margin": 0.095,
    "da_sales": 0.035,
    "nwc_sales": 0.20,
    "capex_sales": 0.035,
    "tax_rate": 0.125,
    "terminal_growth": 0.02,
    "forecast_years": 5
}

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def calculate_cost_of_equity(rf, beta, mrp):
    """CAPM: Re = Rf + β × MRP"""
    return rf + beta * mrp

def calculate_cost_of_debt_capm(rf, beta_d, mrp):
    """Rd via CAPM: Rd = Rf + βd × MRP"""
    return rf + beta_d * mrp

def calculate_cost_of_debt_spread(rf, spread):
    """Rd via credit spread: Rd = Rf + Spread"""
    return rf + spread

def interpolate_spread(rating):
    """Interpolate credit spread for notched ratings (A-, BBB+, etc.)"""
    if rating == "A-":
        # A- is 1/3 of the way from A to BBB
        return CREDIT_SPREADS["A"] + (1/3) * (CREDIT_SPREADS["BBB"] - CREDIT_SPREADS["A"])
    elif rating == "BBB+":
        # BBB+ is 2/3 of the way from A to BBB
        return CREDIT_SPREADS["A"] + (2/3) * (CREDIT_SPREADS["BBB"] - CREDIT_SPREADS["A"])
    elif rating == "BBB-":
        # BBB- is 1/3 of the way from BBB to BB
        return CREDIT_SPREADS["BBB"] + (1/3) * (CREDIT_SPREADS["BB"] - CREDIT_SPREADS["BBB"])
    else:
        return CREDIT_SPREADS.get(rating, 0.01)

def calculate_wacc(d_v, e_v, rd, re, tax_rate):
    """WACC = (D/V) × Rd × (1-T) + (E/V) × Re"""
    return d_v * rd * (1 - tax_rate) + e_v * re

def unlever_beta(beta_l, d_e, tax_rate):
    """Unlever beta: βU = βL / [1 + (1-T)(D/E)]"""
    return beta_l / (1 + (1 - tax_rate) * d_e)

def relever_beta(beta_u, d_e, tax_rate):
    """Relever beta: βL = βU × [1 + (1-T)(D/E)]"""
    return beta_u * (1 + (1 - tax_rate) * d_e)

def d_v_to_d_e(d_v):
    """Convert D/V to D/E"""
    return d_v / (1 - d_v) if d_v < 1 else float('inf')

def d_e_to_d_v(d_e):
    """Convert D/E to D/V"""
    return d_e / (1 + d_e)

def calculate_dcf(base_revenue, revenue_growth, ebit_margin, da_sales, nwc_sales,
                  capex_sales, tax_rate, terminal_growth, wacc, forecast_years=5):
    """Calculate DCF valuation with detailed cash flow projections"""

    # Initialize arrays
    years = list(range(forecast_years + 1))  # 0 = base year, 1-5 = forecast
    revenues = [base_revenue]
    ebits = [0]
    ebiats = [0]
    das = [0]
    delta_nwcs = [0]
    capexs = [0]
    fcfs = [0]
    nwcs = [base_revenue * nwc_sales]  # Base year NWC

    # Project cash flows
    for i in range(1, forecast_years + 1):
        rev = revenues[-1] * (1 + revenue_growth)
        revenues.append(rev)

        ebit = rev * ebit_margin
        ebits.append(ebit)

        ebiat = ebit * (1 - tax_rate)
        ebiats.append(ebiat)

        da = rev * da_sales
        das.append(da)

        nwc = rev * nwc_sales
        delta_nwc = nwc - nwcs[-1]
        nwcs.append(nwc)
        delta_nwcs.append(delta_nwc)

        capex = rev * capex_sales
        capexs.append(capex)

        fcf = ebiat + da - delta_nwc - capex
        fcfs.append(fcf)

    # Terminal value (growing perpetuity)
    terminal_fcf = fcfs[-1] * (1 + terminal_growth)
    terminal_value = terminal_fcf / (wacc - terminal_growth)

    # Discount factors and PVs
    discount_factors = [1 / (1 + wacc) ** i for i in range(forecast_years + 1)]
    pv_fcfs = [fcf * df for fcf, df in zip(fcfs, discount_factors)]
    pv_terminal = terminal_value * discount_factors[-1]

    # Total enterprise value
    enterprise_value = sum(pv_fcfs[1:]) + pv_terminal

    return {
        "years": years,
        "revenues": revenues,
        "ebits": ebits,
        "ebiats": ebiats,
        "das": das,
        "delta_nwcs": delta_nwcs,
        "capexs": capexs,
        "fcfs": fcfs,
        "nwcs": nwcs,
        "terminal_value": terminal_value,
        "discount_factors": discount_factors,
        "pv_fcfs": pv_fcfs,
        "pv_terminal": pv_terminal,
        "enterprise_value": enterprise_value
    }


# =============================================================================
# TABS
# =============================================================================
tab_wacc, tab_beta, tab_dcf, tab_sensitivity, tab_decision, tab_monte_carlo = st.tabs([
    "💰 WACC Calculator",
    "📈 Beta Analysis",
    "🧮 DCF Valuation",
    "🎚️ Sensitivity Analysis",
    "⚖️ The Decision Flip",
    "🎲 Monte Carlo"
])

# =============================================================================
# TAB 1: WACC CALCULATOR
# =============================================================================
with tab_wacc:
    st.markdown("### 💰 Weighted Average Cost of Capital (WACC)")

    st.info("""
    **WACC = (D/V) × Rd × (1-T) + (E/V) × Re**

    The WACC represents the blended cost of capital from all sources (debt and equity),
    accounting for the tax benefit of debt.
    """)

    # Toggle between Corporate and Divisional
    wacc_mode = st.radio(
        "Select WACC Type",
        ["Corporate WACC (Diversified Eaton)", "Divisional WACC (Hydraulics Only)"],
        horizontal=True,
        help="Corporate WACC uses Eaton's overall risk profile. Divisional WACC uses hydraulics-specific risk."
    )

    is_divisional = "Divisional" in wacc_mode

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Capital Structure")

        d_v_pct = st.slider(
            "Debt / Value (D/V)",
            min_value=0.0,
            max_value=50.0,
            value=20.0,
            step=1.0,
            format="%.0f%%",
            help="Target capital structure weight for debt"
        )
        d_v = d_v_pct / 100  # Convert to decimal for calculations

        e_v = 1 - d_v
        st.metric("Equity / Value (E/V)", f"{e_v:.0%}")

        d_e = d_v_to_d_e(d_v)
        st.caption(f"D/E Ratio: {d_e:.2f}")

        st.markdown("#### Tax Rate")
        tax_rate_pct = st.slider(
            "Corporate Tax Rate (τ)",
            min_value=0.0,
            max_value=40.0,
            value=12.5,
            step=0.5,
            format="%.1f%%",
            help="Eaton uses 12.5% (Irish corporate tax rate)"
        )
        tax_rate = tax_rate_pct / 100  # Convert to decimal

    with col2:
        st.markdown("#### Risk-Free Rate")
        rf_choice = st.selectbox(
            "Treasury Maturity",
            list(TREASURY_YIELDS.keys()),
            index=4 if not is_divisional else 6,  # 10-year for corporate, 30-year for divisional
            help="Match maturity to cash flow duration. 30-year for long-lived assets."
        )
        rf = TREASURY_YIELDS[rf_choice]
        st.metric("Risk-Free Rate (Rf)", f"{rf:.2%}")

        st.markdown("#### Market Risk Premium")
        mrp_pct = st.slider(
            "Market Risk Premium (MRP)",
            min_value=3.0,
            max_value=8.0,
            value=5.0,
            step=0.5,
            format="%.1f%%",
            help="Historical average ~5-6%, forward-looking estimates ~4.4-5.6%"
        )
        mrp = mrp_pct / 100  # Convert to decimal

    st.markdown("---")

    col3, col4 = st.columns(2)

    with col3:
        st.markdown("#### Cost of Debt (Rd)")

        rd_method = st.radio(
            "Calculation Method",
            ["CAPM (using debt beta)", "Credit Spread"],
            horizontal=True
        )

        if rd_method == "CAPM (using debt beta)":
            beta_d = st.slider(
                "Debt Beta (βd)",
                min_value=0.0,
                max_value=0.30,
                value=0.10 if is_divisional else 0.07,
                step=0.01,
                help="A-rated: ~0.05, BBB: ~0.10, BB: ~0.24"
            )
            rd = calculate_cost_of_debt_capm(rf, beta_d, mrp)
            st.latex(f"R_d = {rf:.2%} + {beta_d:.2f} \\times {mrp:.1%} = {rd:.2%}")
        else:
            rating = st.selectbox(
                "Credit Rating",
                ["AAA", "AA", "A", "A-", "BBB+", "BBB", "BBB-", "BB", "B"],
                index=3,  # A-
                help="Eaton's credit rating is A-"
            )
            spread = interpolate_spread(rating)
            rd = calculate_cost_of_debt_spread(rf, spread)
            st.latex(f"R_d = {rf:.2%} + {spread:.2%} = {rd:.2%}")
            st.caption(f"Credit spread for {rating}: {spread*100:.0f} bps")

        st.metric("Cost of Debt (Rd)", f"{rd:.2%}", help="Pre-tax cost of debt")

    with col4:
        st.markdown("#### Cost of Equity (Re)")

        default_beta = 1.58 if is_divisional else 1.09
        beta_e = st.slider(
            "Equity Beta (βe)",
            min_value=0.5,
            max_value=2.5,
            value=default_beta,
            step=0.01,
            help="Corporate: ~1.09, Divisional (Hydraulics): ~1.56-1.58"
        )

        re = calculate_cost_of_equity(rf, beta_e, mrp)
        st.latex(f"R_e = {rf:.2%} + {beta_e:.2f} \\times {mrp:.1%} = {re:.2%}")
        st.metric("Cost of Equity (Re)", f"{re:.2%}")

    st.markdown("---")

    # WACC Calculation
    st.markdown("### 📊 WACC Result")

    wacc = calculate_wacc(d_v, e_v, rd, re, tax_rate)

    # Show formula breakdown
    debt_component = d_v * rd * (1 - tax_rate)
    equity_component = e_v * re

    col_result1, col_result2, col_result3 = st.columns(3)

    with col_result1:
        st.metric("Debt Component", f"{debt_component:.2%}",
                  help=f"(D/V) × Rd × (1-T) = {d_v:.0%} × {rd:.2%} × {1-tax_rate:.1%}")

    with col_result2:
        st.metric("Equity Component", f"{equity_component:.2%}",
                  help=f"(E/V) × Re = {e_v:.0%} × {re:.2%}")

    with col_result3:
        st.metric("**WACC**", f"{wacc:.2%}",
                  delta=f"{'Higher risk' if is_divisional else 'Lower risk'}",
                  delta_color="inverse" if is_divisional else "normal")

    # Visual breakdown
    fig = go.Figure(go.Waterfall(
        name="WACC Components",
        orientation="v",
        measure=["relative", "relative", "total"],
        x=["Debt Component<br>(after tax)", "Equity Component", "WACC"],
        y=[debt_component * 100, equity_component * 100, 0],
        text=[f"{debt_component:.2%}", f"{equity_component:.2%}", f"{wacc:.2%}"],
        textposition="outside",
        connector={"line": {"color": "rgb(63, 63, 63)"}},
        decreasing={"marker": {"color": "#667eea"}},
        increasing={"marker": {"color": "#764ba2"}},
        totals={"marker": {"color": "#2ecc71"}}
    ))

    fig.update_layout(
        title="WACC Waterfall Breakdown",
        yaxis_title="Percentage (%)",
        showlegend=False,
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

    # Educational callout
    if is_divisional:
        st.success("""
        **Divisional WACC Insight:** The Hydraulics division has higher systematic risk than
        diversified Eaton because:
        - More cyclical (tied to industrial/construction cycles)
        - Less diversification benefit
        - Higher equity beta from pure-play comparables (~1.56-1.58 vs 1.09)

        This higher WACC leads to **lower valuations** for the same cash flows.
        """)
    else:
        st.info("""
        **Corporate WACC Insight:** Eaton's corporate WACC reflects its diversified portfolio:
        - Multiple business segments reduce overall volatility
        - Lower equity beta (~1.09) due to diversification
        - A- credit rating allows low cost of debt

        Using this lower WACC for a high-risk division would **overvalue** that division.
        """)


# =============================================================================
# TAB 2: BETA ANALYSIS
# =============================================================================
with tab_beta:
    st.markdown("### 📈 Beta Analysis: Unlever & Relever")

    st.info("""
    **Why unlever/relever betas?**

    Equity betas reflect both **business risk** (asset beta) and **financial risk** (leverage).
    To compare companies with different capital structures, we:
    1. **Unlever** each comparable's beta to get the pure asset beta
    2. Take the median/average of asset betas
    3. **Relever** to our target capital structure
    """)

    # Display comparables
    st.markdown("#### Comparable Companies (from Exhibit 8A)")

    comp_df = pd.DataFrame([
        {
            "Company": name,
            "Equity Beta (βL)": data["beta"],
            "D/V": f"{data['d_v']:.1%}",
            "D/E": f"{d_v_to_d_e(data['d_v']):.2f}",
            "Credit Rating": data["rating"],
            "Description": data["description"]
        }
        for name, data in COMPARABLES.items()
    ])

    st.dataframe(comp_df, use_container_width=True, hide_index=True)

    st.markdown("---")

    # Unlevering calculations
    st.markdown("#### Step 1: Unlever Comparable Betas")

    tax_for_unlever_pct = st.slider(
        "Tax Rate for Unlevering",
        min_value=0.0,
        max_value=40.0,
        value=12.5,
        step=0.5,
        format="%.1f%%",
        key="unlever_tax"
    )
    tax_for_unlever = tax_for_unlever_pct / 100  # Convert to decimal

    # Calculate unlevered betas
    unlever_results = []
    for name, data in COMPARABLES.items():
        d_e = d_v_to_d_e(data["d_v"])
        beta_u = unlever_beta(data["beta"], d_e, tax_for_unlever)
        unlever_results.append({
            "Company": name,
            "Equity Beta (βL)": data["beta"],
            "D/E": d_e,
            "Asset Beta (βU)": beta_u
        })

    unlever_df = pd.DataFrame(unlever_results)

    # Format for display
    display_df = unlever_df.copy()
    display_df["Equity Beta (βL)"] = display_df["Equity Beta (βL)"].apply(lambda x: f"{x:.2f}")
    display_df["D/E"] = display_df["D/E"].apply(lambda x: f"{x:.2f}")
    display_df["Asset Beta (βU)"] = display_df["Asset Beta (βU)"].apply(lambda x: f"{x:.3f}")

    st.dataframe(display_df, use_container_width=True, hide_index=True)

    st.latex(r"\beta_U = \frac{\beta_L}{1 + (1-T) \times (D/E)}")

    # Statistics
    asset_betas = unlever_df["Asset Beta (βU)"].values

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Mean Asset Beta", f"{np.mean(asset_betas):.3f}")
    with col2:
        # Exclude Eaton for pure comparables
        pure_comps = [r["Asset Beta (βU)"] for r in unlever_results if r["Company"] != "Eaton Corp"]
        st.metric("Median (excl. Eaton)", f"{np.median(pure_comps):.3f}")
    with col3:
        helios_beta = [r["Asset Beta (βU)"] for r in unlever_results if r["Company"] == "Helios Technologies"][0]
        st.metric("Helios (Best Comparable)", f"{helios_beta:.3f}")

    st.markdown("---")

    # Relevering
    st.markdown("#### Step 2: Relever to Target Capital Structure")

    col_relever1, col_relever2 = st.columns(2)

    with col_relever1:
        beta_u_choice = st.radio(
            "Asset Beta to Use",
            ["Median of Comparables", "Helios Only (Best Pure-Play)", "Custom"],
            help="Helios is ~80% hydraulics revenue, making it the best comparable"
        )

        if beta_u_choice == "Median of Comparables":
            selected_beta_u = np.median(pure_comps)
        elif beta_u_choice == "Helios Only (Best Pure-Play)":
            selected_beta_u = helios_beta
        else:
            selected_beta_u = st.number_input("Custom Asset Beta", value=1.40, step=0.01)

    with col_relever2:
        target_d_v_pct = st.slider(
            "Target D/V for Division",
            min_value=0.0,
            max_value=40.0,
            value=20.0,
            step=1.0,
            format="%.0f%%",
            key="relever_dv"
        )
        target_d_v = target_d_v_pct / 100  # Convert to decimal
        target_d_e = d_v_to_d_e(target_d_v)
        st.caption(f"Target D/E: {target_d_e:.2f}")

    # Calculate relevered beta
    relevered_beta = relever_beta(selected_beta_u, target_d_e, tax_for_unlever)

    st.markdown("#### Result")

    st.latex(rf"\beta_L = \beta_U \times [1 + (1-T) \times (D/E)] = {selected_beta_u:.3f} \times [1 + {1-tax_for_unlever:.3f} \times {target_d_e:.2f}] = {relevered_beta:.2f}")

    col_result1, col_result2 = st.columns(2)
    with col_result1:
        st.metric("Asset Beta (βU)", f"{selected_beta_u:.3f}")
    with col_result2:
        st.metric("Relevered Equity Beta (βL)", f"{relevered_beta:.2f}",
                  delta=f"+{relevered_beta - selected_beta_u:.2f} from leverage")

    # Visualization
    st.markdown("#### Beta Comparison")

    fig = go.Figure()

    # Add bars for each company
    companies = list(COMPARABLES.keys())
    equity_betas = [COMPARABLES[c]["beta"] for c in companies]
    asset_betas_list = [unlever_results[i]["Asset Beta (βU)"] for i in range(len(companies))]

    fig.add_trace(go.Bar(
        name='Equity Beta (Levered)',
        x=companies,
        y=equity_betas,
        marker_color='#667eea'
    ))

    fig.add_trace(go.Bar(
        name='Asset Beta (Unlevered)',
        x=companies,
        y=asset_betas_list,
        marker_color='#2ecc71'
    ))

    # Add horizontal line for selected asset beta
    fig.add_hline(y=selected_beta_u, line_dash="dash", line_color="red",
                  annotation_text=f"Selected βU: {selected_beta_u:.2f}")

    # Add horizontal line for relevered beta
    fig.add_hline(y=relevered_beta, line_dash="dot", line_color="orange",
                  annotation_text=f"Relevered βL: {relevered_beta:.2f}")

    fig.update_layout(
        title="Equity Beta vs Asset Beta by Company",
        yaxis_title="Beta",
        barmode='group',
        height=450
    )

    st.plotly_chart(fig, use_container_width=True)

    st.success(f"""
    **Summary:** Using the {beta_u_choice.lower()}, the divisional equity beta for Hydraulics
    is **{relevered_beta:.2f}** at a {target_d_v:.0%} D/V capital structure.

    This is significantly higher than Eaton's corporate beta of 1.09, reflecting the
    concentrated risk of the Hydraulics business.
    """)


# =============================================================================
# TAB 3: DCF VALUATION
# =============================================================================
with tab_dcf:
    st.markdown("### 🧮 DCF Valuation Model")

    st.info("""
    **Enterprise Value = PV(Projected FCFs) + PV(Terminal Value)**

    This model projects Free Cash Flows for 5 years, then applies a terminal value
    using the Gordon Growth perpetuity formula.
    """)

    # Input assumptions
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("#### Revenue Assumptions")
        base_revenue = st.number_input(
            "Base Revenue ($M)",
            value=DCF_DEFAULTS["base_revenue"],
            step=50,
            help="Hydraulics revenue excl. Filtration & Grips"
        )
        revenue_growth_pct = st.slider(
            "Revenue Growth Rate",
            min_value=0.0,
            max_value=10.0,
            value=DCF_DEFAULTS["revenue_growth"] * 100,
            step=0.5,
            format="%.1f%%"
        )
        revenue_growth = revenue_growth_pct / 100

    with col2:
        st.markdown("#### Margin & Tax")
        ebit_margin_pct = st.slider(
            "EBIT Margin",
            min_value=5.0,
            max_value=20.0,
            value=DCF_DEFAULTS["ebit_margin"] * 100,
            step=0.5,
            format="%.1f%%",
            help="Operating profit margin"
        )
        ebit_margin = ebit_margin_pct / 100

        dcf_tax_rate_pct = st.slider(
            "Tax Rate",
            min_value=0.0,
            max_value=40.0,
            value=DCF_DEFAULTS["tax_rate"] * 100,
            step=0.5,
            format="%.1f%%",
            key="dcf_tax"
        )
        dcf_tax_rate = dcf_tax_rate_pct / 100

    with col3:
        st.markdown("#### Investment Ratios")
        da_sales_pct = st.slider(
            "D&A / Sales",
            min_value=1.0,
            max_value=10.0,
            value=DCF_DEFAULTS["da_sales"] * 100,
            step=0.5,
            format="%.1f%%"
        )
        da_sales = da_sales_pct / 100

        capex_sales_pct = st.slider(
            "CapEx / Sales",
            min_value=1.0,
            max_value=10.0,
            value=DCF_DEFAULTS["capex_sales"] * 100,
            step=0.5,
            format="%.1f%%"
        )
        capex_sales = capex_sales_pct / 100

        nwc_sales_pct = st.slider(
            "NWC / Sales",
            min_value=5.0,
            max_value=30.0,
            value=DCF_DEFAULTS["nwc_sales"] * 100,
            step=1.0,
            format="%.0f%%"
        )
        nwc_sales = nwc_sales_pct / 100

    st.markdown("---")

    col4, col5 = st.columns(2)

    with col4:
        st.markdown("#### Discount Rate")
        dcf_wacc_pct = st.slider(
            "WACC",
            min_value=4.0,
            max_value=12.0,
            value=8.7,  # Divisional WACC
            step=0.1,
            format="%.1f%%",
            help="Use 6.8% for corporate, 8.7% for divisional"
        )
        dcf_wacc = dcf_wacc_pct / 100

    with col5:
        st.markdown("#### Terminal Value")
        terminal_growth_pct = st.slider(
            "Terminal Growth Rate (g)",
            min_value=0.0,
            max_value=4.0,
            value=DCF_DEFAULTS["terminal_growth"] * 100,
            step=0.5,
            format="%.1f%%",
            help="Should not exceed long-term GDP growth (~2-3%)"
        )
        terminal_growth = terminal_growth_pct / 100

    # Calculate DCF
    dcf_result = calculate_dcf(
        base_revenue=base_revenue,
        revenue_growth=revenue_growth,
        ebit_margin=ebit_margin,
        da_sales=da_sales,
        nwc_sales=nwc_sales,
        capex_sales=capex_sales,
        tax_rate=dcf_tax_rate,
        terminal_growth=terminal_growth,
        wacc=dcf_wacc
    )

    st.markdown("---")

    # Results
    st.markdown("### 📊 Valuation Results")

    col_res1, col_res2, col_res3 = st.columns(3)

    pv_fcfs_total = sum(dcf_result["pv_fcfs"][1:])

    with col_res1:
        st.metric("PV of FCFs (Years 1-5)", f"${pv_fcfs_total:,.0f}M")
    with col_res2:
        st.metric("PV of Terminal Value", f"${dcf_result['pv_terminal']:,.0f}M")
    with col_res3:
        st.metric("**Enterprise Value**", f"${dcf_result['enterprise_value']:,.0f}M",
                  delta=f"vs $3,300M offer")

    # TV as % of total
    tv_pct = dcf_result['pv_terminal'] / dcf_result['enterprise_value'] * 100

    if tv_pct > 80:
        st.warning(f"⚠️ Terminal Value is {tv_pct:.0f}% of total value. This is quite high - be careful with terminal assumptions!")
    else:
        st.caption(f"Terminal Value represents {tv_pct:.0f}% of Enterprise Value")

    # Cash flow table
    st.markdown("#### Projected Cash Flows")

    cf_data = {
        "Year": [f"Year {i}" for i in dcf_result["years"]],
        "Revenue": [f"${r:,.0f}" for r in dcf_result["revenues"]],
        "EBIT": [f"${e:,.0f}" if e > 0 else "—" for e in dcf_result["ebits"]],
        "EBIAT": [f"${e:,.0f}" if e > 0 else "—" for e in dcf_result["ebiats"]],
        "D&A": [f"${d:,.0f}" if d > 0 else "—" for d in dcf_result["das"]],
        "ΔNWC": [f"${d:,.0f}" if d != 0 else "—" for d in dcf_result["delta_nwcs"]],
        "CapEx": [f"${c:,.0f}" if c > 0 else "—" for c in dcf_result["capexs"]],
        "FCF": [f"${f:,.0f}" if f > 0 else "—" for f in dcf_result["fcfs"]],
        "Discount Factor": [f"{df:.4f}" for df in dcf_result["discount_factors"]],
        "PV of FCF": [f"${pv:,.0f}" if pv > 0 else "—" for pv in dcf_result["pv_fcfs"]]
    }
    cf_df = pd.DataFrame(cf_data)
    cf_df.loc[0, "Year"] = "Base (2019)"

    st.dataframe(cf_df, use_container_width=True, hide_index=True)

    # FCF Chart
    fig = make_subplots(specs=[[{"secondary_y": True}]])

    years_plot = list(range(1, len(dcf_result["fcfs"])))
    fcfs_plot = dcf_result["fcfs"][1:]
    pv_fcfs_plot = dcf_result["pv_fcfs"][1:]

    fig.add_trace(
        go.Bar(name="FCF", x=[f"Year {y}" for y in years_plot], y=fcfs_plot, marker_color="#667eea"),
        secondary_y=False
    )

    fig.add_trace(
        go.Scatter(name="PV of FCF", x=[f"Year {y}" for y in years_plot], y=pv_fcfs_plot,
                   mode="lines+markers", line=dict(color="#e74c3c", width=3)),
        secondary_y=True
    )

    fig.update_layout(title="Free Cash Flow Projection", height=400)
    fig.update_yaxes(title_text="FCF ($M)", secondary_y=False)
    fig.update_yaxes(title_text="PV of FCF ($M)", secondary_y=True)

    st.plotly_chart(fig, use_container_width=True)

    # Formula reminder
    with st.expander("📚 FCF Formula Reminder"):
        st.latex(r"FCF = EBIAT + D\&A - \Delta NWC - CapEx")
        st.latex(r"EBIAT = EBIT \times (1 - \tau)")
        st.latex(r"TV = \frac{FCF_n \times (1+g)}{WACC - g}")


# =============================================================================
# TAB 4: SENSITIVITY ANALYSIS
# =============================================================================
with tab_sensitivity:
    st.markdown("### 🎚️ Sensitivity Analysis")

    st.info("""
    **Why sensitivity analysis?**

    DCF valuations depend heavily on assumptions. Sensitivity analysis shows how robust
    your conclusion is by varying key inputs. If small changes flip your decision,
    you need to be more careful about your assumptions.
    """)

    # One-way sensitivity
    st.markdown("#### One-Way Sensitivity: WACC Impact on Value")

    # Use current DCF assumptions but vary WACC
    wacc_range = np.arange(0.05, 0.11, 0.005)
    values_by_wacc = []

    for w in wacc_range:
        result = calculate_dcf(
            base_revenue=base_revenue,
            revenue_growth=revenue_growth,
            ebit_margin=ebit_margin,
            da_sales=da_sales,
            nwc_sales=nwc_sales,
            capex_sales=capex_sales,
            tax_rate=dcf_tax_rate,
            terminal_growth=terminal_growth,
            wacc=w
        )
        values_by_wacc.append(result["enterprise_value"])

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=wacc_range * 100,
        y=values_by_wacc,
        mode='lines+markers',
        name='Enterprise Value',
        line=dict(color='#667eea', width=3)
    ))

    # Add horizontal line for $3.3B offer
    fig.add_hline(y=3300, line_dash="dash", line_color="green",
                  annotation_text="Danfoss Offer: $3,300M")

    # Add vertical lines for corporate and divisional WACC
    fig.add_vline(x=6.8, line_dash="dot", line_color="blue",
                  annotation_text="Corporate WACC: 6.8%")
    fig.add_vline(x=8.7, line_dash="dot", line_color="red",
                  annotation_text="Divisional WACC: 8.7%")

    fig.update_layout(
        title="Enterprise Value vs WACC (One-Way Sensitivity)",
        xaxis_title="WACC (%)",
        yaxis_title="Enterprise Value ($M)",
        height=450
    )

    st.plotly_chart(fig, use_container_width=True)

    # Find breakeven WACC
    # Interpolate to find where value = $3.3B
    for i in range(len(wacc_range) - 1):
        if values_by_wacc[i] >= 3300 >= values_by_wacc[i+1]:
            # Linear interpolation
            breakeven_wacc = wacc_range[i] + (3300 - values_by_wacc[i]) / (values_by_wacc[i+1] - values_by_wacc[i]) * 0.005
            st.success(f"**Breakeven WACC: {breakeven_wacc:.2%}** — At this discount rate, the DCF value equals the $3.3B offer.")
            break

    st.markdown("---")

    # Two-way sensitivity
    st.markdown("#### Two-Way Sensitivity: WACC × Terminal Growth")

    wacc_2way = np.arange(0.055, 0.105, 0.005)
    growth_2way = np.arange(0.01, 0.035, 0.005)

    # Create matrix
    sensitivity_matrix = np.zeros((len(growth_2way), len(wacc_2way)))

    for i, g in enumerate(growth_2way):
        for j, w in enumerate(wacc_2way):
            result = calculate_dcf(
                base_revenue=base_revenue,
                revenue_growth=revenue_growth,
                ebit_margin=ebit_margin,
                da_sales=da_sales,
                nwc_sales=nwc_sales,
                capex_sales=capex_sales,
                tax_rate=dcf_tax_rate,
                terminal_growth=g,
                wacc=w
            )
            sensitivity_matrix[i, j] = result["enterprise_value"]

    # Create heatmap
    fig = go.Figure(data=go.Heatmap(
        z=sensitivity_matrix,
        x=[f"{w:.1%}" for w in wacc_2way],
        y=[f"{g:.1%}" for g in growth_2way],
        colorscale="RdYlGn",
        text=[[f"${v:,.0f}" for v in row] for row in sensitivity_matrix],
        texttemplate="%{text}",
        textfont={"size": 10},
        zmid=3300,  # Center color scale at offer price
        colorbar=dict(title="Value ($M)")
    ))

    fig.update_layout(
        title="Two-Way Sensitivity: Enterprise Value ($M)<br><sub>Green = Above $3.3B offer, Red = Below $3.3B offer</sub>",
        xaxis_title="WACC",
        yaxis_title="Terminal Growth Rate",
        height=500
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # Two-way: EBIT Margin × Revenue Growth
    st.markdown("#### Two-Way Sensitivity: EBIT Margin × Revenue Growth")

    margin_2way = np.arange(0.07, 0.13, 0.01)
    rev_growth_2way = np.arange(0.01, 0.04, 0.005)

    sensitivity_matrix2 = np.zeros((len(rev_growth_2way), len(margin_2way)))

    for i, rg in enumerate(rev_growth_2way):
        for j, m in enumerate(margin_2way):
            result = calculate_dcf(
                base_revenue=base_revenue,
                revenue_growth=rg,
                ebit_margin=m,
                da_sales=da_sales,
                nwc_sales=nwc_sales,
                capex_sales=capex_sales,
                tax_rate=dcf_tax_rate,
                terminal_growth=terminal_growth,
                wacc=dcf_wacc
            )
            sensitivity_matrix2[i, j] = result["enterprise_value"]

    fig2 = go.Figure(data=go.Heatmap(
        z=sensitivity_matrix2,
        x=[f"{m:.0%}" for m in margin_2way],
        y=[f"{rg:.1%}" for rg in rev_growth_2way],
        colorscale="RdYlGn",
        text=[[f"${v:,.0f}" for v in row] for row in sensitivity_matrix2],
        texttemplate="%{text}",
        textfont={"size": 10},
        zmid=3300,
        colorbar=dict(title="Value ($M)")
    ))

    fig2.update_layout(
        title="Two-Way Sensitivity: Enterprise Value ($M)<br><sub>At current WACC assumption</sub>",
        xaxis_title="EBIT Margin",
        yaxis_title="Revenue Growth Rate",
        height=500
    )

    st.plotly_chart(fig2, use_container_width=True)


# =============================================================================
# TAB 5: THE DECISION FLIP
# =============================================================================
with tab_decision:
    st.markdown("### ⚖️ The Decision Flip: Corporate vs Divisional WACC")

    st.error("""
    **Core Learning Objective:** Using the wrong discount rate can produce **opposite decisions**.
    """)

    # Side-by-side comparison
    col1, col2 = st.columns(2)

    # Corporate WACC scenario
    corporate_result = calculate_dcf(
        base_revenue=2202,
        revenue_growth=0.02,
        ebit_margin=0.095,
        da_sales=0.035,
        nwc_sales=0.20,
        capex_sales=0.035,
        tax_rate=0.125,
        terminal_growth=0.02,
        wacc=0.068  # Corporate WACC
    )

    # Divisional WACC scenario
    divisional_result = calculate_dcf(
        base_revenue=2202,
        revenue_growth=0.02,
        ebit_margin=0.095,
        da_sales=0.035,
        nwc_sales=0.20,
        capex_sales=0.035,
        tax_rate=0.125,
        terminal_growth=0.02,
        wacc=0.087  # Divisional WACC
    )

    with col1:
        st.markdown("#### 🏢 Corporate WACC Approach")
        st.markdown("*Using diversified Eaton's risk profile*")

        st.metric("WACC", "6.8%")
        st.metric("Equity Beta", "1.09")
        st.metric("Enterprise Value", f"${corporate_result['enterprise_value']:,.0f}M")

        corp_premium = (corporate_result['enterprise_value'] - 3300) / 3300 * 100

        if corp_premium > 0:
            st.error(f"**Offer at {abs(corp_premium):.0f}% DISCOUNT** to fair value")
            st.markdown("### ❌ REJECT the offer")
        else:
            st.success(f"**Offer at {abs(corp_premium):.0f}% PREMIUM** to fair value")
            st.markdown("### ✅ ACCEPT the offer")

    with col2:
        st.markdown("#### 🔧 Divisional WACC Approach")
        st.markdown("*Using hydraulics-specific risk profile*")

        st.metric("WACC", "8.7%")
        st.metric("Equity Beta", "1.56-1.58")
        st.metric("Enterprise Value", f"${divisional_result['enterprise_value']:,.0f}M")

        div_premium = (3300 - divisional_result['enterprise_value']) / divisional_result['enterprise_value'] * 100

        if div_premium > 0:
            st.success(f"**Offer at {div_premium:.0f}% PREMIUM** to fair value")
            st.markdown("### ✅ ACCEPT the offer")
        else:
            st.error(f"**Offer at {abs(div_premium):.0f}% DISCOUNT** to fair value")
            st.markdown("### ❌ REJECT the offer")

    st.markdown("---")

    # Visual comparison
    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=["Corporate WACC (6.8%)", "Divisional WACC (8.7%)"],
        y=[corporate_result['enterprise_value'], divisional_result['enterprise_value']],
        marker_color=['#3498db', '#e74c3c'],
        text=[f"${corporate_result['enterprise_value']:,.0f}M", f"${divisional_result['enterprise_value']:,.0f}M"],
        textposition='outside'
    ))

    fig.add_hline(y=3300, line_dash="dash", line_color="green", line_width=3,
                  annotation_text="Danfoss Offer: $3,300M")

    fig.update_layout(
        title="The $1 Billion Question: Same Cash Flows, Different Values",
        yaxis_title="Enterprise Value ($M)",
        showlegend=False,
        height=450
    )

    st.plotly_chart(fig, use_container_width=True)

    # Key insight
    value_diff = corporate_result['enterprise_value'] - divisional_result['enterprise_value']

    st.warning(f"""
    **Value Difference: ${value_diff:,.0f}M ({value_diff/divisional_result['enterprise_value']*100:.0f}%)**

    The same cash flows, same growth assumptions, same terminal value methodology —
    but a **{100 * (0.087 - 0.068):.1f} percentage point difference in WACC** creates a
    **${value_diff:,.0f}M difference in valuation**.

    This is why **choosing the right discount rate is as important as forecasting cash flows**.
    """)

    # Interactive slider to see the flip
    st.markdown("---")
    st.markdown("#### 🎚️ Interactive: Watch the Decision Flip")

    interactive_wacc_pct = st.slider(
        "Adjust WACC",
        min_value=5.0,
        max_value=10.0,
        value=6.8,
        step=0.1,
        format="%.1f%%",
        key="interactive_wacc"
    )
    interactive_wacc = interactive_wacc_pct / 100

    interactive_result = calculate_dcf(
        base_revenue=2202,
        revenue_growth=0.02,
        ebit_margin=0.095,
        da_sales=0.035,
        nwc_sales=0.20,
        capex_sales=0.035,
        tax_rate=0.125,
        terminal_growth=0.02,
        wacc=interactive_wacc
    )

    col_int1, col_int2, col_int3 = st.columns(3)

    with col_int1:
        st.metric("WACC", f"{interactive_wacc:.2%}")

    with col_int2:
        st.metric("Enterprise Value", f"${interactive_result['enterprise_value']:,.0f}M")

    with col_int3:
        if interactive_result['enterprise_value'] > 3300:
            premium_pct = (interactive_result['enterprise_value'] - 3300) / 3300 * 100
            st.metric("vs Offer", f"{premium_pct:.0f}% discount", delta="REJECT", delta_color="inverse")
        else:
            premium_pct = (3300 - interactive_result['enterprise_value']) / interactive_result['enterprise_value'] * 100
            st.metric("vs Offer", f"{premium_pct:.0f}% premium", delta="ACCEPT", delta_color="normal")

    # Summary table
    st.markdown("---")
    st.markdown("### 📋 Summary: Key Numbers to Remember")

    summary_data = {
        "Metric": ["WACC", "Equity Beta (βe)", "Cost of Equity (Re)", "Enterprise Value", "vs $3.3B Offer", "Decision"],
        "Corporate": ["6.8%", "1.09", "~7.84%", "$3,780M", "15% discount", "❌ REJECT"],
        "Divisional": ["8.7%", "1.56-1.58", "~10.29%", "$2,710M", "18% premium", "✅ ACCEPT"]
    }

    summary_df = pd.DataFrame(summary_data)
    st.dataframe(summary_df, use_container_width=True, hide_index=True)


# =============================================================================
# TAB 6: MONTE CARLO SIMULATION
# =============================================================================
with tab_monte_carlo:
    st.markdown("### 🎲 Monte Carlo Simulation")

    st.info("""
    **What is Monte Carlo Simulation?**

    Instead of using single-point estimates, Monte Carlo simulation runs thousands of scenarios
    with randomly sampled inputs from defined distributions. This gives you:
    - A **probability distribution** of possible valuations
    - **Confidence intervals** around your estimate
    - Understanding of which inputs drive the most **uncertainty**
    """)

    # Simulation parameters
    col_sim1, col_sim2 = st.columns(2)

    with col_sim1:
        st.markdown("#### Simulation Settings")
        n_simulations = st.select_slider(
            "Number of Simulations",
            options=[1000, 5000, 10000, 25000, 50000],
            value=10000,
            help="More simulations = smoother distribution but slower"
        )

        offer_price = st.number_input(
            "Offer Price ($M)",
            value=3300,
            step=100,
            help="The $3.3B Danfoss offer"
        )

    with col_sim2:
        st.markdown("#### Base Case Assumptions")
        mc_base_revenue = st.number_input("Base Revenue ($M)", value=2202, step=50, key="mc_rev")
        mc_tax_rate_pct = st.slider("Tax Rate", 10.0, 30.0, 12.5, 0.5, format="%.1f%%", key="mc_tax")
        mc_tax_rate = mc_tax_rate_pct / 100

    st.markdown("---")
    st.markdown("### 📊 Define Input Distributions")
    st.caption("Set the range of uncertainty for each input. Values will be sampled uniformly between min and max.")

    col_dist1, col_dist2, col_dist3 = st.columns(3)

    with col_dist1:
        st.markdown("##### WACC")
        wacc_min_pct = st.slider("Min WACC", 5.0, 10.0, 6.0, 0.5, format="%.1f%%", key="wacc_min")
        wacc_max_pct = st.slider("Max WACC", 5.0, 12.0, 9.5, 0.5, format="%.1f%%", key="wacc_max")
        wacc_min = wacc_min_pct / 100
        wacc_max = wacc_max_pct / 100

        st.markdown("##### Revenue Growth")
        growth_min_pct = st.slider("Min Growth", 0.0, 5.0, 1.0, 0.5, format="%.1f%%", key="growth_min")
        growth_max_pct = st.slider("Max Growth", 0.0, 6.0, 3.0, 0.5, format="%.1f%%", key="growth_max")
        growth_min = growth_min_pct / 100
        growth_max = growth_max_pct / 100

    with col_dist2:
        st.markdown("##### EBIT Margin")
        margin_min_pct = st.slider("Min Margin", 5.0, 15.0, 8.0, 0.5, format="%.1f%%", key="margin_min")
        margin_max_pct = st.slider("Max Margin", 5.0, 15.0, 11.0, 0.5, format="%.1f%%", key="margin_max")
        margin_min = margin_min_pct / 100
        margin_max = margin_max_pct / 100

        st.markdown("##### Terminal Growth")
        term_growth_min_pct = st.slider("Min Term. Growth", 0.0, 3.0, 1.5, 0.5, format="%.1f%%", key="tg_min")
        term_growth_max_pct = st.slider("Max Term. Growth", 1.0, 4.0, 2.5, 0.5, format="%.1f%%", key="tg_max")
        term_growth_min = term_growth_min_pct / 100
        term_growth_max = term_growth_max_pct / 100

    with col_dist3:
        st.markdown("##### D&A / Sales")
        da_min_pct = st.slider("Min D&A", 2.0, 6.0, 3.0, 0.5, format="%.1f%%", key="da_min")
        da_max_pct = st.slider("Max D&A", 2.0, 6.0, 4.0, 0.5, format="%.1f%%", key="da_max")
        da_min = da_min_pct / 100
        da_max = da_max_pct / 100

        st.markdown("##### CapEx / Sales")
        capex_min_pct = st.slider("Min CapEx", 2.0, 6.0, 3.0, 0.5, format="%.1f%%", key="capex_min")
        capex_max_pct = st.slider("Max CapEx", 2.0, 6.0, 4.0, 0.5, format="%.1f%%", key="capex_max")
        capex_min = capex_min_pct / 100
        capex_max = capex_max_pct / 100

    st.markdown("---")

    # Run simulation button
    if st.button("🚀 Run Monte Carlo Simulation", type="primary", use_container_width=True):

        # Progress bar
        progress_bar = st.progress(0)
        status_text = st.empty()

        # Store results
        enterprise_values = []
        simulation_inputs = {
            "wacc": [],
            "revenue_growth": [],
            "ebit_margin": [],
            "terminal_growth": [],
            "da_sales": [],
            "capex_sales": []
        }

        # Run simulations
        for i in range(n_simulations):
            # Sample random inputs from uniform distributions
            sim_wacc = np.random.uniform(wacc_min, wacc_max)
            sim_growth = np.random.uniform(growth_min, growth_max)
            sim_margin = np.random.uniform(margin_min, margin_max)
            sim_term_growth = np.random.uniform(term_growth_min, term_growth_max)
            sim_da = np.random.uniform(da_min, da_max)
            sim_capex = np.random.uniform(capex_min, capex_max)

            # Ensure WACC > terminal growth (required for perpetuity formula)
            if sim_wacc <= sim_term_growth:
                sim_term_growth = sim_wacc - 0.01

            # Calculate DCF value
            result = calculate_dcf(
                base_revenue=mc_base_revenue,
                revenue_growth=sim_growth,
                ebit_margin=sim_margin,
                da_sales=sim_da,
                nwc_sales=0.20,  # Fixed for simplicity
                capex_sales=sim_capex,
                tax_rate=mc_tax_rate,
                terminal_growth=sim_term_growth,
                wacc=sim_wacc
            )

            enterprise_values.append(result["enterprise_value"])

            # Store inputs for sensitivity analysis
            simulation_inputs["wacc"].append(sim_wacc)
            simulation_inputs["revenue_growth"].append(sim_growth)
            simulation_inputs["ebit_margin"].append(sim_margin)
            simulation_inputs["terminal_growth"].append(sim_term_growth)
            simulation_inputs["da_sales"].append(sim_da)
            simulation_inputs["capex_sales"].append(sim_capex)

            # Update progress every 100 iterations
            if i % 100 == 0:
                progress_bar.progress(i / n_simulations)
                status_text.text(f"Running simulation {i:,} of {n_simulations:,}...")

        progress_bar.progress(1.0)
        status_text.text(f"✅ Completed {n_simulations:,} simulations!")

        # Convert to numpy array
        ev_array = np.array(enterprise_values)

        # Calculate statistics
        mean_ev = np.mean(ev_array)
        median_ev = np.median(ev_array)
        std_ev = np.std(ev_array)
        p10 = np.percentile(ev_array, 10)
        p25 = np.percentile(ev_array, 25)
        p75 = np.percentile(ev_array, 75)
        p90 = np.percentile(ev_array, 90)

        # Probability of value > offer price
        prob_above_offer = np.sum(ev_array > offer_price) / n_simulations * 100
        prob_below_offer = 100 - prob_above_offer

        st.markdown("---")
        st.markdown("### 📈 Simulation Results")

        # Key metrics
        col_res1, col_res2, col_res3, col_res4 = st.columns(4)

        with col_res1:
            st.metric("Mean Value", f"${mean_ev:,.0f}M")
            st.metric("Median Value", f"${median_ev:,.0f}M")

        with col_res2:
            st.metric("Std Deviation", f"${std_ev:,.0f}M")
            st.metric("10th Percentile", f"${p10:,.0f}M")

        with col_res3:
            st.metric("25th Percentile", f"${p25:,.0f}M")
            st.metric("75th Percentile", f"${p75:,.0f}M")

        with col_res4:
            st.metric("90th Percentile", f"${p90:,.0f}M")
            st.metric(
                f"P(Value > ${offer_price:,}M)",
                f"{prob_above_offer:.1f}%",
                delta="REJECT likely" if prob_above_offer > 50 else "ACCEPT likely",
                delta_color="inverse" if prob_above_offer > 50 else "normal"
            )

        st.markdown("---")

        # Distribution histogram
        st.markdown("#### Value Distribution")

        fig = go.Figure()

        # Histogram
        fig.add_trace(go.Histogram(
            x=ev_array,
            nbinsx=50,
            name="Enterprise Value Distribution",
            marker_color="#667eea",
            opacity=0.7
        ))

        # Vertical line for offer price
        fig.add_vline(x=offer_price, line_dash="dash", line_color="green", line_width=3,
                      annotation_text=f"Offer: ${offer_price:,}M")

        # Vertical line for mean
        fig.add_vline(x=mean_ev, line_dash="dot", line_color="red", line_width=2,
                      annotation_text=f"Mean: ${mean_ev:,.0f}M")

        # Add percentile lines
        fig.add_vline(x=p10, line_dash="dot", line_color="orange", line_width=1,
                      annotation_text="P10")
        fig.add_vline(x=p90, line_dash="dot", line_color="orange", line_width=1,
                      annotation_text="P90")

        fig.update_layout(
            title=f"Enterprise Value Distribution ({n_simulations:,} simulations)",
            xaxis_title="Enterprise Value ($M)",
            yaxis_title="Frequency",
            showlegend=False,
            height=450
        )

        st.plotly_chart(fig, use_container_width=True)

        # Decision insight
        if prob_above_offer > 70:
            st.error(f"""
            **Recommendation: LIKELY REJECT**

            Based on {n_simulations:,} simulations, there's a **{prob_above_offer:.1f}% probability**
            that the fair value exceeds the ${offer_price:,}M offer. The offer appears to be at a
            discount to intrinsic value in most scenarios.
            """)
        elif prob_above_offer < 30:
            st.success(f"""
            **Recommendation: LIKELY ACCEPT**

            Based on {n_simulations:,} simulations, there's only a **{prob_above_offer:.1f}% probability**
            that the fair value exceeds the ${offer_price:,}M offer. The offer appears to be at a
            premium to intrinsic value in most scenarios.
            """)
        else:
            st.warning(f"""
            **Recommendation: UNCERTAIN**

            Based on {n_simulations:,} simulations, there's a **{prob_above_offer:.1f}% probability**
            that the fair value exceeds the ${offer_price:,}M offer. The decision is sensitive to
            your assumptions - more analysis needed.
            """)

        st.markdown("---")

        # Tornado chart - sensitivity analysis
        st.markdown("#### 🌪️ Tornado Chart: Input Sensitivity")
        st.caption("Shows which inputs have the largest impact on valuation uncertainty")

        # Calculate correlations
        correlations = {}
        for input_name, input_values in simulation_inputs.items():
            corr = np.corrcoef(input_values, ev_array)[0, 1]
            correlations[input_name] = corr

        # Sort by absolute correlation
        sorted_inputs = sorted(correlations.items(), key=lambda x: abs(x[1]), reverse=True)

        # Create tornado chart
        input_names = [x[0].replace("_", " ").title() for x in sorted_inputs]
        corr_values = [x[1] for x in sorted_inputs]

        colors = ['#e74c3c' if c < 0 else '#2ecc71' for c in corr_values]

        fig_tornado = go.Figure()

        fig_tornado.add_trace(go.Bar(
            y=input_names,
            x=corr_values,
            orientation='h',
            marker_color=colors,
            text=[f"{c:.2f}" for c in corr_values],
            textposition='outside'
        ))

        fig_tornado.update_layout(
            title="Correlation with Enterprise Value",
            xaxis_title="Correlation Coefficient",
            yaxis_title="Input Variable",
            height=400,
            xaxis=dict(range=[-1, 1])
        )

        fig_tornado.add_vline(x=0, line_color="black", line_width=1)

        st.plotly_chart(fig_tornado, use_container_width=True)

        st.caption("""
        **How to read:** Positive correlation (green) means higher input → higher value.
        Negative correlation (red) means higher input → lower value. Larger bars = more sensitive inputs.
        """)

        # Scatter plots for top 2 drivers
        st.markdown("---")
        st.markdown("#### 📊 Value Drivers: Scatter Plots")

        # Check if statsmodels is available for trendlines
        try:
            import statsmodels
            has_statsmodels = True
        except ImportError:
            has_statsmodels = False

        col_scatter1, col_scatter2 = st.columns(2)

        with col_scatter1:
            top_input = sorted_inputs[0][0]
            scatter_kwargs = {
                "x": simulation_inputs[top_input],
                "y": ev_array,
                "labels": {"x": top_input.replace("_", " ").title(), "y": "Enterprise Value ($M)"},
                "title": f"EV vs {top_input.replace('_', ' ').title()}"
            }
            if has_statsmodels:
                scatter_kwargs["trendline"] = "ols"
            fig_scatter1 = px.scatter(**scatter_kwargs)
            fig_scatter1.update_traces(marker=dict(size=3, opacity=0.3))
            fig_scatter1.update_layout(height=350)
            st.plotly_chart(fig_scatter1, use_container_width=True)

        with col_scatter2:
            second_input = sorted_inputs[1][0]
            scatter_kwargs = {
                "x": simulation_inputs[second_input],
                "y": ev_array,
                "labels": {"x": second_input.replace("_", " ").title(), "y": "Enterprise Value ($M)"},
                "title": f"EV vs {second_input.replace('_', ' ').title()}"
            }
            if has_statsmodels:
                scatter_kwargs["trendline"] = "ols"
            fig_scatter2 = px.scatter(**scatter_kwargs)
            fig_scatter2.update_traces(marker=dict(size=3, opacity=0.3))
            fig_scatter2.update_layout(height=350)
            st.plotly_chart(fig_scatter2, use_container_width=True)

        if not has_statsmodels:
            st.caption("💡 Install `statsmodels` (`pip install statsmodels`) to show trendlines on scatter plots.")

        # Summary statistics table
        st.markdown("---")
        st.markdown("#### 📋 Summary Statistics")

        stats_df = pd.DataFrame({
            "Statistic": ["Mean", "Median", "Std Dev", "Min", "Max", "10th Percentile", "25th Percentile",
                          "75th Percentile", "90th Percentile", f"P(Value > ${offer_price:,}M)"],
            "Value": [
                f"${mean_ev:,.0f}M",
                f"${median_ev:,.0f}M",
                f"${std_ev:,.0f}M",
                f"${np.min(ev_array):,.0f}M",
                f"${np.max(ev_array):,.0f}M",
                f"${p10:,.0f}M",
                f"${p25:,.0f}M",
                f"${p75:,.0f}M",
                f"${p90:,.0f}M",
                f"{prob_above_offer:.1f}%"
            ]
        })

        st.dataframe(stats_df, use_container_width=True, hide_index=True)

    # Documentation section - always visible at the bottom
    st.markdown("---")
    st.markdown("### 📚 Understanding Monte Carlo Simulation")

    with st.expander("Why Use Monte Carlo Simulation?", expanded=False):
        st.markdown("""
### The Problem with Point Estimates

Traditional DCF analysis has a fundamental problem: **false precision**.

When you present a single-point estimate like "$3.78 billion," it implies a level of
certainty that doesn't exist. Consider the Eaton case:

| WACC Used | Enterprise Value | Decision |
|-----------|------------------|----------|
| Corporate (6.8%) | $3.78B | ❌ REJECT offer |
| Divisional (8.7%) | $2.71B | ✅ ACCEPT offer |

**Which is right?** The honest answer is: we don't know exactly. The true WACC is
somewhere in a range, not a precise number.

### What Monte Carlo Does Differently

Instead of asking *"What is THE value?"*, Monte Carlo asks:
> *"Given our uncertainty about inputs, what is the **distribution** of possible values?"*

This lets us make statements like:
> "There's a **65% probability** the fair value exceeds the $3.3B offer."

This is much more honest and useful for decision-making than a single point estimate.
        """)

    with st.expander("How Monte Carlo Works", expanded=False):
        st.markdown("""
### Step-by-Step Process

**Step 1: Define Input Distributions**

For each uncertain input, specify a reasonable range:
```
WACC:            6.0% to 9.5%
Revenue Growth:  1.0% to 3.0%
EBIT Margin:     8.0% to 11.0%
Terminal Growth: 1.5% to 2.5%
```

**Step 2: Random Sampling**

For each simulation:
1. Randomly pick a value for each input from its distribution
2. Run the DCF model with those inputs
3. Store the resulting enterprise value

**Step 3: Repeat Many Times**

Run 10,000+ simulations to build a distribution of possible values.

**Step 4: Analyze the Distribution**

| Metric | What It Tells You |
|--------|-------------------|
| **Mean** | Average of all simulated values |
| **Median** | Middle value (50th percentile) |
| **Std Dev** | How much uncertainty exists |
| **P10/P90** | 80% confidence interval |
| **P(Value > Offer)** | Probability the offer undervalues the asset |
        """)

    with st.expander("Decision Framework", expanded=False):
        st.markdown("""
### How to Interpret P(Value > Offer)

| Probability | Interpretation | Recommendation |
|-------------|----------------|----------------|
| **> 80%** | Offer is almost certainly too low | 🔴 Strong REJECT |
| **60-80%** | Offer is likely below fair value | 🟠 Lean REJECT |
| **40-60%** | True value is highly uncertain | 🟡 More analysis needed |
| **20-40%** | Offer is likely above fair value | 🟢 Lean ACCEPT |
| **< 20%** | Offer is almost certainly generous | 🟢 Strong ACCEPT |

### Key Insight

If 80% of simulations show value > offer, you're likely leaving money on the table
by accepting. If only 20% show value > offer, the offer is generous.

**Don't over-interpret small differences:** If P(Value > Offer) is 52% vs 48%,
the decision is genuinely uncertain — that's valuable information!
        """)

    with st.expander("Understanding Tornado Charts", expanded=False):
        st.markdown("""
### What is a Tornado Chart?

A tornado chart shows which inputs have the **largest impact on valuation uncertainty**
by calculating the correlation between each input and the output value.

### How to Read It

- **Longer bars** = More sensitive inputs (focus your analysis here!)
- **Green bars (positive correlation)** = Higher input → Higher value
- **Red bars (negative correlation)** = Higher input → Lower value

### Typical Findings in DCF Models

1. **WACC** usually has the largest impact (negative correlation)
   - Higher WACC → Lower value
2. **Terminal growth** often has second-largest impact (positive)
   - Higher terminal growth → Higher value
3. **EBIT margin** affects near-term cash flows significantly
4. **D&A and CapEx** often have smaller impacts (they partially offset each other)

### What to Do With This Information

- **Focus due diligence** on the most sensitive inputs
- **Narrow the ranges** for inputs that matter most
- **Don't waste time** refining inputs that barely affect the result
        """)

    with st.expander("Monte Carlo vs Traditional Sensitivity Analysis", expanded=False):
        st.markdown("""
### Comparison

| Feature | Two-Way Tables | Monte Carlo |
|---------|----------------|-------------|
| Variables varied | 2 at a time | All simultaneously |
| Interactions | Missed | Captured |
| Output | Grid of values | Full distribution |
| Probability | Not provided | Explicitly calculated |
| Decision support | "Value ranges from X to Y" | "65% chance value > offer" |

### When to Use Each

**Two-Way Sensitivity Tables:**
- Quick sanity checks
- Understanding individual variable impacts
- Presentation to non-technical audiences

**Monte Carlo Simulation:**
- Final valuation for decision-making
- When multiple inputs are uncertain
- When you need probability statements
- When interactions between variables matter
        """)

    with st.expander("Practical Tips", expanded=False):
        st.markdown("""
### Getting Good Results

1. **Choose reasonable ranges**
   - Garbage in, garbage out
   - Use historical data, analyst estimates, or management guidance
   - When in doubt, widen the range

2. **Use uniform distributions for simplicity**
   - Unless you have strong reason to believe inputs are normally distributed
   - Triangular distributions are good if you have a "most likely" estimate

3. **Run enough simulations**
   - 10,000 is usually sufficient for stable results
   - More doesn't hurt (just takes longer)
   - If results change significantly when you re-run, need more simulations

4. **Check for impossible combinations**
   - WACC must be > terminal growth (built into our model)
   - Watch for negative margins or revenues

5. **Present the distribution, not just the mean**
   - The whole point is showing uncertainty
   - Always show the histogram and key percentiles

6. **Be honest about what you don't know**
   - Wide distributions are OK — they reflect real uncertainty
   - Narrow distributions should be justified with data
        """)


# =============================================================================
# SIDEBAR
# =============================================================================
st.sidebar.markdown("## 📊 DCF Analysis")
st.sidebar.markdown("""
This module covers:
- **WACC Calculator** - Build discount rate step-by-step
- **Beta Analysis** - Unlever/relever comparable betas
- **DCF Valuation** - Full model with projections
- **Sensitivity Analysis** - Test your assumptions
- **Decision Flip** - See how WACC changes everything
- **Monte Carlo** - 🆕 Probabilistic valuation

**Case Context:**
Eaton selling Hydraulics to Danfoss for $3.3B
""")

st.sidebar.markdown("---")
st.sidebar.markdown("##### Key Formulas")
st.sidebar.latex(r"WACC = \frac{D}{V}R_d(1-T) + \frac{E}{V}R_e")
st.sidebar.latex(r"R_e = R_f + \beta_e \times MRP")
st.sidebar.latex(r"TV = \frac{FCF(1+g)}{WACC-g}")

st.sidebar.markdown("---")
st.sidebar.markdown("##### Quick Reference")
st.sidebar.markdown("""
| Input | Corporate | Divisional |
|-------|-----------|------------|
| WACC | 6.8% | 8.7% |
| βe | 1.09 | 1.58 |
| Value | $3.78B | $2.71B |
""")
