"""
Math for Finance
PV, NPV, IRR, Annuities, Loan Amortization, FV Calculators
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import date, timedelta
import sys
sys.path.append('..')

from utils.time_value import (
    present_value, future_value, net_present_value, internal_rate_of_return,
    npv_profile, annuity_pv, annuity_fv, annuity_payment, perpetuity_pv,
    loan_amortization_schedule, xnpv, xirr, effective_annual_rate
)
from utils.visualizations import (
    create_cash_flow_timeline, create_npv_profile,
    create_amortization_chart, create_amortization_balance_chart
)

st.set_page_config(page_title="Math for Finance", layout="wide")

# Page header
st.markdown("""
<h1 style="text-align: center;">📐 Math for Finance</h1>
<p style="text-align: center; color: #666; font-size: 1.1rem;">
    Master the building blocks of financial analysis
</p>
""", unsafe_allow_html=True)

st.markdown("---")

# Create tabs for different calculators
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "💵 Present Value", "📈 Future Value", "🎯 Project Evaluation", "🔄 Annuities",
    "♾️ Perpetuities", "🏠 Loan Amortization", "📅 XNPV/XIRR"
])

# =============================================================================
# TAB 1: Present Value Calculator
# =============================================================================
with tab1:
    st.markdown("## 💵 Present Value")

    col_intro, col_formula = st.columns([2, 1])
    with col_intro:
        st.markdown("""
        > **"A dollar today is worth more than a dollar tomorrow."**

        Present Value answers the question: *What is a future amount of money worth today?*

        **Real-world examples:**
        - 🎰 You win a lottery that pays $1M in 10 years. What's it worth now?
        - 💼 A client promises to pay you $50,000 in 3 years. What's the fair value today?
        - 🏢 An investment will return $500,000 in 5 years. How much should you pay for it?
        """)

    with col_formula:
        st.markdown("#### Formula")
        st.latex(r"PV = \frac{FV}{(1 + r)^n}")
        st.markdown("""
        - **PV** = Present Value
        - **FV** = Future Value
        - **r** = Discount rate
        - **n** = Number of periods
        """)

    st.markdown("---")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("#### 🎛️ Inputs")
        pv_fv = st.number_input("💰 Future Value ($)", value=100000.0, step=1000.0,
                                 key="pv_fv", help="The amount you'll receive in the future")
        pv_rate = st.slider("📊 Discount Rate (%)", min_value=1, max_value=30, value=10, key="pv_rate_slider")
        pv_rate_decimal = pv_rate / 100
        pv_periods = st.slider("⏱️ Years", min_value=1, max_value=50, value=5, key="pv_periods")

    with col2:
        st.markdown("#### 📊 Results")

        result_pv = present_value(pv_fv, pv_rate_decimal, pv_periods)
        discount_amount = pv_fv - result_pv

        res_col1, res_col2 = st.columns(2)
        with res_col1:
            st.metric("Present Value", f"${result_pv:,.2f}",
                      delta=f"-${discount_amount:,.0f} discount", delta_color="off")
        with res_col2:
            st.metric("Discount Factor", f"{result_pv/pv_fv:.4f}")

        # Visual breakdown
        st.markdown("##### 🧮 Step-by-step")
        st.code(f"""
Step 1: Identify values
   FV = ${pv_fv:,.2f}
   r  = {pv_rate}% = {pv_rate_decimal:.4f}
   n  = {pv_periods} years

Step 2: Calculate discount factor
   (1 + r)^n = (1 + {pv_rate_decimal:.4f})^{pv_periods} = {(1+pv_rate_decimal)**pv_periods:.4f}

Step 3: Calculate PV
   PV = ${pv_fv:,.2f} ÷ {(1+pv_rate_decimal)**pv_periods:.4f}
   PV = ${result_pv:,.2f}
        """)

    # Insight box
    st.info(f"""
    💡 **Insight:** At {pv_rate}% discount rate, receiving ${pv_fv:,.0f} in {pv_periods} years
    is equivalent to receiving ${result_pv:,.0f} today. That's a {(discount_amount/pv_fv)*100:.1f}% discount!
    """)

# =============================================================================
# TAB 2: Future Value Calculator
# =============================================================================
with tab2:
    st.markdown("## 📈 Future Value")

    col_intro, col_formula = st.columns([2, 1])
    with col_intro:
        st.markdown("""
        > **"The power of compound interest is the eighth wonder of the world."** — Albert Einstein

        Future Value shows how money grows over time with compound interest.

        **Real-world examples:**
        - 💰 You invest $10,000 today at 8% annual return. What will you have in 20 years?
        - 🎓 Save for your child's college starting at birth. How much will you have at age 18?
        - 🏖️ Plan your retirement: How much will your savings grow to?
        """)

    with col_formula:
        st.markdown("#### Formulas")
        st.latex(r"FV = PV \times (1 + r)^n")
        st.caption("Discrete Compounding")
        st.latex(r"FV = PV \times e^{r \times n}")
        st.caption("Continuous Compounding")

    st.markdown("---")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("#### 🎛️ Inputs")
        fv_pv = st.number_input("💵 Starting Amount ($)", value=10000.0, step=1000.0, key="fv_pv")
        fv_rate = st.slider("📊 Annual Return (%)", min_value=1, max_value=25, value=8, key="fv_rate_slider")
        fv_rate_decimal = fv_rate / 100
        fv_periods = st.slider("⏱️ Investment Period (years)", min_value=1, max_value=50, value=20, key="fv_periods")
        fv_continuous = st.toggle("Use Continuous Compounding", key="fv_continuous",
                                   help="Banks use discrete; theoretical models often use continuous")

    with col2:
        st.markdown("#### 📊 Results")

        result_fv = future_value(fv_pv, fv_rate_decimal, fv_periods, fv_continuous)
        total_gain = result_fv - fv_pv

        res_col1, res_col2 = st.columns(2)
        with res_col1:
            st.metric("Future Value", f"${result_fv:,.2f}", delta=f"+${total_gain:,.0f}")
        with res_col2:
            multiplier = result_fv / fv_pv
            st.metric("Money Multiplier", f"{multiplier:.2f}x")

        res_col3, res_col4 = st.columns(2)
        with res_col3:
            st.metric("Total Return", f"{((result_fv/fv_pv)-1)*100:.1f}%")
        with res_col4:
            st.metric("Interest Earned", f"${total_gain:,.2f}")

    # Growth visualization
    st.markdown("#### 📈 Growth Over Time")
    periods_range = list(range(fv_periods + 1))
    if fv_continuous:
        values = [fv_pv * np.exp(fv_rate_decimal * t) for t in periods_range]
    else:
        values = [fv_pv * (1 + fv_rate_decimal) ** t for t in periods_range]

    df = pd.DataFrame({'Year': periods_range, 'Portfolio Value': values})
    st.area_chart(df.set_index('Year'), use_container_width=True)

    # Rule of 72
    st.markdown("---")
    rule72_years = 72 / fv_rate
    st.success(f"""
    🎯 **Rule of 72:** At {fv_rate}% return, your money doubles approximately every **{rule72_years:.1f} years**.
    In {fv_periods} years, your money goes through roughly **{fv_periods/rule72_years:.1f} doublings**!
    """)

    # EAR Calculator
    with st.expander("🔬 Advanced: Effective Annual Rate (EAR) Calculator"):
        st.markdown("""
        When interest compounds more frequently than annually, the effective rate is higher than the stated rate.
        """)
        col3, col4 = st.columns(2)
        with col3:
            ear_nominal = st.number_input("Stated Annual Rate (%)", value=12.0, step=0.5, key="ear_nom")
            ear_periods = st.selectbox("Compounding Frequency",
                                        options=[1, 2, 4, 12, 52, 365],
                                        format_func=lambda x: {1: "Annual", 2: "Semi-annual",
                                                               4: "Quarterly", 12: "Monthly",
                                                               52: "Weekly", 365: "Daily"}[x])
        with col4:
            ear = effective_annual_rate(ear_nominal/100, ear_periods)
            st.metric("Effective Annual Rate", f"{ear*100:.4f}%")
            st.metric("Extra from Compounding", f"+{(ear - ear_nominal/100)*100:.4f}%")

# =============================================================================
# TAB 3: NPV & IRR Calculator
# =============================================================================
with tab3:
    st.markdown("## 🎯 Project Evaluation Metrics")

    st.markdown("""
    > **The complete toolkit for capital budgeting decisions**

    This tab covers all major project evaluation metrics: NPV, IRR, Payback Period, ROI, and Profitability Index.
    """)

    st.warning("""
    ⚠️ **Excel Trap:** Excel's `NPV()` function starts at period 1, not period 0!
    In Excel, use: `=CF0 + NPV(rate, CF1:CFn)`. This calculator handles it correctly.
    """)

    st.markdown("---")

    # Project input section
    st.markdown("### 💼 Project Cash Flows")

    col_input1, col_input2 = st.columns([2, 1])

    with col_input1:
        # Project type selector for quick examples
        project_type = st.selectbox("📋 Quick Example (or customize below)",
                                     ["Custom", "New Equipment", "Marketing Campaign", "R&D Project"],
                                     key="project_type")

        if project_type == "New Equipment":
            default_cfs = [-500000, 150000, 150000, 150000, 150000, 150000]
        elif project_type == "Marketing Campaign":
            default_cfs = [-100000, 40000, 60000, 50000, 30000]
        elif project_type == "R&D Project":
            default_cfs = [-200000, -50000, 0, 100000, 200000, 300000]
        else:
            default_cfs = [-100000, 25000, 30000, 35000, 40000, 45000]

        num_periods = st.number_input("Number of periods", value=len(default_cfs),
                                       min_value=2, max_value=15, key="npv_num")

    with col_input2:
        discount_rate = st.slider("📊 Required Return / Discount Rate (%)",
                                   min_value=1, max_value=30, value=10, key="npv_rate_slider")
        discount_rate_decimal = discount_rate / 100

    st.markdown("**Enter cash flows:** (negative = outflow, positive = inflow)")
    cash_flows = []
    cols = st.columns(min(int(num_periods), 6))

    for i in range(int(num_periods)):
        col_idx = i % 6
        with cols[col_idx]:
            default_val = default_cfs[i] if i < len(default_cfs) else 0
            cf = st.number_input(f"Year {i}", value=float(default_val),
                                  step=1000.0, key=f"cf_{i}",
                                  help="Initial investment" if i == 0 else f"Year {i} cash flow")
            cash_flows.append(cf)

    # Calculate all metrics
    npv = net_present_value(discount_rate_decimal, cash_flows)
    irr = internal_rate_of_return(cash_flows)
    total_inflows = sum([cf for cf in cash_flows if cf > 0])
    total_outflows = abs(sum([cf for cf in cash_flows if cf < 0]))

    # Calculate Payback Period
    cumulative = []
    running_total = 0
    for cf in cash_flows:
        running_total += cf
        cumulative.append(running_total)

    payback_period = None
    for i in range(1, len(cumulative)):
        if cumulative[i-1] < 0 and cumulative[i] >= 0:
            # Linear interpolation for exact payback
            payback_period = (i - 1) + abs(cumulative[i-1]) / cash_flows[i]
            break

    # Calculate Discounted Payback Period
    discounted_cfs = [cf / ((1 + discount_rate_decimal) ** t) for t, cf in enumerate(cash_flows)]
    cumulative_discounted = []
    running_total_disc = 0
    for dcf in discounted_cfs:
        running_total_disc += dcf
        cumulative_discounted.append(running_total_disc)

    discounted_payback = None
    for i in range(1, len(cumulative_discounted)):
        if cumulative_discounted[i-1] < 0 and cumulative_discounted[i] >= 0:
            discounted_payback = (i - 1) + abs(cumulative_discounted[i-1]) / discounted_cfs[i]
            break

    # Calculate ROI
    roi = (total_inflows - total_outflows) / total_outflows if total_outflows > 0 else 0

    # Calculate Profitability Index
    pv_of_inflows = sum([cf / ((1 + discount_rate_decimal) ** t) for t, cf in enumerate(cash_flows) if cf > 0])
    pv_of_outflows = abs(sum([cf / ((1 + discount_rate_decimal) ** t) for t, cf in enumerate(cash_flows) if cf < 0]))
    profitability_index = pv_of_inflows / pv_of_outflows if pv_of_outflows > 0 else 0

    st.markdown("---")

    # Results Dashboard
    st.markdown("### 📊 Decision Dashboard")

    metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)

    with metric_col1:
        if npv > 0:
            st.success(f"**NPV**\n### ${npv:,.0f}\n✅ Accept")
        else:
            st.error(f"**NPV**\n### ${npv:,.0f}\n❌ Reject")

    with metric_col2:
        if irr is not None:
            if irr > discount_rate_decimal:
                st.success(f"**IRR**\n### {irr*100:.2f}%\n✅ > {discount_rate}% hurdle")
            else:
                st.error(f"**IRR**\n### {irr*100:.2f}%\n❌ < {discount_rate}% hurdle")
        else:
            st.warning("**IRR**\n### N/A\n⚠️ Multiple/No solution")

    with metric_col3:
        if profitability_index > 1:
            st.success(f"**Profitability Index**\n### {profitability_index:.2f}\n✅ > 1.0")
        else:
            st.error(f"**Profitability Index**\n### {profitability_index:.2f}\n❌ < 1.0")

    with metric_col4:
        st.info(f"**ROI**\n### {roi*100:.1f}%\n📈 Total Return")

    st.markdown("---")

    # Payback Period Section
    st.markdown("### ⏱️ Payback Analysis")

    payback_col1, payback_col2 = st.columns(2)

    with payback_col1:
        st.markdown("#### Simple Payback Period")
        if payback_period is not None:
            st.metric("Payback Period", f"{payback_period:.2f} years")
            st.caption("Time to recover initial investment (ignores time value of money)")
        else:
            st.warning("Investment never fully recovered within the project timeline")

        st.markdown("#### Discounted Payback Period")
        if discounted_payback is not None:
            st.metric("Discounted Payback", f"{discounted_payback:.2f} years")
            st.caption(f"Time to recover investment in present value terms (at {discount_rate}% discount rate)")
        else:
            st.warning("Investment never fully recovered in PV terms")

    with payback_col2:
        st.markdown("#### Cumulative Cash Flow")
        payback_df = pd.DataFrame({
            'Year': list(range(len(cash_flows))),
            'Cash Flow': cash_flows,
            'Cumulative': cumulative,
            'Discounted CF': [round(x, 2) for x in discounted_cfs],
            'Cumulative (Discounted)': [round(x, 2) for x in cumulative_discounted]
        })

        # Highlight the payback year
        st.dataframe(payback_df, use_container_width=True, height=250)

    # Cumulative cash flow chart
    st.markdown("#### 📈 Cumulative Cash Flow Over Time")
    chart_df = pd.DataFrame({
        'Year': list(range(len(cash_flows))),
        'Cumulative (Undiscounted)': cumulative,
        'Cumulative (Discounted)': cumulative_discounted
    })
    st.line_chart(chart_df.set_index('Year'), use_container_width=True)

    st.markdown("---")

    # Visualizations
    col3, col4 = st.columns(2)

    with col3:
        st.markdown("#### 💰 Cash Flow Timeline")
        fig_timeline = create_cash_flow_timeline(cash_flows, title="")
        st.plotly_chart(fig_timeline, use_container_width=True)

    with col4:
        st.markdown("#### 📉 NPV Profile")
        st.caption("See how NPV changes with different discount rates")
        rates, npvs = npv_profile(cash_flows, rate_range=(-0.1, 0.5))
        fig_profile = create_npv_profile(rates, npvs, irr, title="")
        st.plotly_chart(fig_profile, use_container_width=True)

    # Educational Section
    with st.expander("📚 Understanding the Metrics"):
        st.markdown("""
        ### Decision Rules Summary

        | Metric | Formula | Decision Rule | Pros | Cons |
        |--------|---------|---------------|------|------|
        | **NPV** | Σ CF_t/(1+r)^t | Accept if NPV > 0 | Measures absolute value creation | Doesn't show efficiency |
        | **IRR** | Rate where NPV = 0 | Accept if IRR > required return | Easy to understand as % | Multiple IRRs possible |
        | **Payback** | Time to recover investment | Accept if < target | Simple, measures liquidity risk | Ignores time value & post-payback CFs |
        | **Discounted Payback** | Time to recover in PV terms | Accept if < target | Accounts for time value | Still ignores post-payback CFs |
        | **ROI** | (Returns - Investment)/Investment | Higher is better | Simple percentage return | Ignores time value |
        | **Profitability Index** | PV(inflows)/PV(outflows) | Accept if PI > 1 | Good for capital rationing | Can conflict with NPV for mutually exclusive projects |

        ### When to Use Each Metric

        - **NPV**: Best overall metric for value creation - use as primary decision tool
        - **IRR**: Useful for communicating returns to stakeholders in percentage terms
        - **Payback**: Use when liquidity/risk is a concern, or for quick screening
        - **Profitability Index**: Use when comparing projects under capital constraints
        - **ROI**: Use for simple comparisons, but be aware of its limitations
        """)

# =============================================================================
# TAB 4: Annuities Calculator
# =============================================================================
with tab4:
    st.markdown("## 🔄 Annuities")

    col_intro, col_types = st.columns([2, 1])
    with col_intro:
        st.markdown("""
        > **Equal payments at regular intervals**

        An annuity is a series of equal payments made at fixed intervals. They're everywhere!

        **Real-world examples:**
        - 🏠 Mortgage payments
        - 🚗 Car loan payments
        - 💰 Retirement withdrawals
        - 🎓 Scholarship disbursements
        - 📺 Subscription services
        """)

    with col_types:
        st.markdown("#### Two Types")
        st.markdown("""
        **Ordinary Annuity**
        - Payments at END of period
        - Most loans work this way

        **Annuity Due**
        - Payments at START of period
        - Rent, insurance premiums
        """)

    st.markdown("---")

    calc_type = st.radio("🧮 What do you want to calculate?",
                          ["Present Value", "Future Value", "Payment Amount"],
                          horizontal=True, key="ann_type",
                          help="Choose based on what you're trying to find")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("#### 🎛️ Inputs")

        if calc_type == "Payment Amount":
            ann_pv = st.number_input("💰 Loan Amount ($)", value=250000.0,
                                      step=5000.0, key="ann_pv",
                                      help="The total amount you're borrowing")
        else:
            ann_pmt = st.number_input("💵 Payment per Period ($)", value=1000.0,
                                       step=100.0, key="ann_pmt")

        ann_rate = st.slider("📊 Interest Rate per Period (%)",
                              min_value=1, max_value=20, value=5, key="ann_rate_slider")
        ann_rate_decimal = ann_rate / 100

        ann_periods = st.number_input("🔢 Number of Payments", value=30, min_value=1, max_value=360, key="ann_per")
        ann_due = st.toggle("Annuity Due (payments at beginning)", key="ann_due")

    with col2:
        st.markdown("#### 📊 Results")

        if calc_type == "Present Value":
            result = annuity_pv(ann_pmt, ann_rate_decimal, ann_periods, ann_due)
            st.metric("Present Value of Annuity", f"${result:,.2f}")
            total_paid = ann_pmt * ann_periods
            st.metric("Total of All Payments", f"${total_paid:,.2f}")
            st.metric("Interest Component", f"${total_paid - result:,.2f}")
            formula = r"PV = PMT \times \frac{1 - (1+r)^{-n}}{r}"

        elif calc_type == "Future Value":
            result = annuity_fv(ann_pmt, ann_rate_decimal, ann_periods, ann_due)
            st.metric("Future Value of Annuity", f"${result:,.2f}")
            total_contributed = ann_pmt * ann_periods
            st.metric("Total Contributions", f"${total_contributed:,.2f}")
            st.metric("Interest Earned", f"${result - total_contributed:,.2f}")
            formula = r"FV = PMT \times \frac{(1+r)^{n} - 1}{r}"

        else:  # Payment Amount
            result = annuity_payment(ann_pv, ann_rate_decimal, ann_periods, ann_due)
            st.metric("Payment per Period", f"${result:,.2f}")
            total_paid = result * ann_periods
            st.metric("Total You'll Pay", f"${total_paid:,.2f}")
            st.metric("Total Interest", f"${total_paid - ann_pv:,.2f}")
            formula = r"PMT = PV \times \frac{r}{1 - (1+r)^{-n}}"

        st.markdown("---")
        st.markdown("**Formula used:**")
        st.latex(formula)

        if ann_due:
            st.info("📝 Annuity Due adjustment: multiply by (1 + r)")

# =============================================================================
# TAB 5: Perpetuities Calculator
# =============================================================================
with tab5:
    st.markdown("## ♾️ Perpetuities")

    col_intro, col_formula = st.columns([2, 1])
    with col_intro:
        st.markdown("""
        > **Cash flows that last forever**

        A perpetuity is an infinite series of payments. While nothing truly lasts forever,
        many financial instruments are modeled as perpetuities.

        **Real-world examples:**
        - 🏛️ British Consol bonds (government bonds with no maturity)
        - 🎓 University endowments
        - 📈 Preferred stock dividends
        - 🏢 Real estate with stable rent
        - 🧮 Terminal value in DCF models
        """)

    with col_formula:
        st.markdown("#### Formulas")
        st.latex(r"PV = \frac{PMT}{r}")
        st.caption("No growth")
        st.latex(r"PV = \frac{PMT}{r - g}")
        st.caption("With growth (Gordon Growth Model)")

    st.markdown("---")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("#### 🎛️ Inputs")
        perp_pmt = st.number_input("💵 Payment per Period ($)", value=10000.0,
                                    step=500.0, key="perp_pmt",
                                    help="The annual cash flow you'll receive forever")
        perp_rate = st.slider("📊 Discount Rate (%)", min_value=1, max_value=20, value=8, key="perp_rate_slider")
        perp_rate_decimal = perp_rate / 100

        st.markdown("---")
        use_growth = st.toggle("Add Growth (Gordon Growth Model)", key="use_growth")
        if use_growth:
            perp_growth = st.slider("📈 Growth Rate (%)", min_value=0, max_value=perp_rate-1,
                                     value=2, key="perp_g_slider")
            perp_growth_decimal = perp_growth / 100
        else:
            perp_growth_decimal = 0

    with col2:
        st.markdown("#### 📊 Results")

        if perp_growth_decimal < perp_rate_decimal:
            if use_growth:
                pv_perp = perpetuity_pv(perp_pmt, perp_rate_decimal, perp_growth_decimal)
                st.metric("PV of Growing Perpetuity", f"${pv_perp:,.2f}")

                # Show what it means
                st.info(f"""
                💡 **Interpretation:** To receive ${perp_pmt:,.0f}/year growing at {perp_growth}%/year
                forever, you'd need to invest **${pv_perp:,.0f}** today at {perp_rate}% return.
                """)
            else:
                pv_perp = perp_pmt / perp_rate_decimal
                st.metric("PV of Perpetuity", f"${pv_perp:,.2f}")

                # Show what it means
                st.info(f"""
                💡 **Interpretation:** To receive ${perp_pmt:,.0f}/year forever,
                you'd need **${pv_perp:,.0f}** invested at {perp_rate}% return.
                """)

            # Verification
            annual_return = pv_perp * perp_rate_decimal
            st.markdown("##### ✅ Verification")
            st.code(f"${pv_perp:,.0f} × {perp_rate}% = ${annual_return:,.0f}/year")
        else:
            st.error("❌ Growth rate must be less than discount rate!")

    # Educational insight
    st.markdown("---")
    st.markdown("### 🎓 Why This Matters")
    st.markdown("""
    The perpetuity formula is the foundation of many valuation techniques:

    | Application | How Perpetuity Is Used |
    |-------------|------------------------|
    | Stock Valuation | Gordon Growth Model: `P = D/(r-g)` |
    | DCF Terminal Value | Assumes stable growth forever after forecast period |
    | Real Estate | Capitalizing net operating income |
    | Bond Pricing | Consol bonds priced as perpetuities |
    """)

# =============================================================================
# TAB 6: Loan Amortization
# =============================================================================
with tab6:
    st.markdown("## 🏠 Loan Amortization")

    st.markdown("""
    > **See where your money really goes**

    Ever wonder why your early loan payments feel like they barely touch the principal?
    This calculator shows exactly how each payment splits between interest and principal.
    """)

    st.markdown("---")

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("#### 🎛️ Loan Details")

        # Quick presets
        loan_type = st.selectbox("📋 Loan Type (or customize)",
                                  ["Custom", "30-Year Mortgage", "15-Year Mortgage", "5-Year Car Loan", "Student Loan"],
                                  key="loan_type")

        if loan_type == "30-Year Mortgage":
            default_p, default_r, default_y = 350000, 6.5, 30
        elif loan_type == "15-Year Mortgage":
            default_p, default_r, default_y = 350000, 6.0, 15
        elif loan_type == "5-Year Car Loan":
            default_p, default_r, default_y = 35000, 7.0, 5
        elif loan_type == "Student Loan":
            default_p, default_r, default_y = 50000, 5.5, 10
        else:
            default_p, default_r, default_y = 300000, 6.5, 30

        loan_principal = st.number_input("💰 Loan Amount ($)", value=float(default_p),
                                          step=5000.0, key="loan_p")
        loan_rate = st.slider("📊 Annual Interest Rate (%)", min_value=1.0, max_value=15.0,
                               value=float(default_r), step=0.25, key="loan_r_slider")
        loan_rate_decimal = loan_rate / 100
        loan_years = st.number_input("⏱️ Loan Term (years)", value=default_y, min_value=1, max_value=40, key="loan_y")

        loan_freq = st.selectbox("📅 Payment Frequency",
                                  options=[12, 26, 52, 4, 1],
                                  format_func=lambda x: {12: "Monthly", 26: "Bi-weekly",
                                                         52: "Weekly", 4: "Quarterly",
                                                         1: "Annual"}[x],
                                  key="loan_f")

    total_periods = loan_years * loan_freq
    schedule = loan_amortization_schedule(loan_principal, loan_rate_decimal, total_periods, loan_freq)

    with col2:
        st.markdown("#### 📊 Payment Summary")

        payment = schedule[0]['payment']
        total_payments = payment * total_periods
        total_interest = total_payments - loan_principal

        st.metric("Monthly Payment", f"${payment:,.2f}")

        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Total Payments", f"${total_payments:,.2f}")
        with col_b:
            st.metric("Total Interest", f"${total_interest:,.2f}",
                      delta=f"{(total_interest/loan_principal)*100:.0f}% of principal", delta_color="off")

        # Interest ratio visualization
        interest_pct = (total_interest / total_payments) * 100
        st.markdown("##### 💸 Where Your Money Goes")
        st.progress(interest_pct / 100)
        st.caption(f"Interest: {interest_pct:.1f}% | Principal: {100-interest_pct:.1f}%")

    # Visualizations
    st.markdown("---")
    col3, col4 = st.columns(2)

    with col3:
        st.markdown("#### 📊 Payment Breakdown Over Time")
        st.caption("Watch how interest decreases and principal increases")
        fig_amort = create_amortization_chart(schedule)
        st.plotly_chart(fig_amort, use_container_width=True)

    with col4:
        st.markdown("#### 📉 Remaining Balance")
        st.caption("Your loan balance shrinks slowly at first, then accelerates")
        fig_balance = create_amortization_balance_chart(schedule)
        st.plotly_chart(fig_balance, use_container_width=True)

    # Key milestones
    st.markdown("---")
    st.markdown("#### 🏆 Key Milestones")

    # Find when principal exceeds interest
    crossover_period = None
    for i, row in enumerate(schedule):
        if row['principal'] > row['interest']:
            crossover_period = i + 1
            break

    # Find halfway point
    halfway_balance = loan_principal / 2
    halfway_period = None
    for i, row in enumerate(schedule):
        if row['balance'] <= halfway_balance:
            halfway_period = i + 1
            break

    mile_col1, mile_col2, mile_col3 = st.columns(3)
    with mile_col1:
        if crossover_period:
            years_to_crossover = crossover_period / loan_freq
            st.success(f"🎯 **Payment {crossover_period}** ({years_to_crossover:.1f} years)\nPrincipal exceeds interest")
    with mile_col2:
        if halfway_period:
            years_to_halfway = halfway_period / loan_freq
            st.info(f"🏁 **Payment {halfway_period}** ({years_to_halfway:.1f} years)\nLoan is half paid off")
    with mile_col3:
        st.success(f"🎉 **Payment {total_periods}** ({loan_years} years)\nLoan fully paid!")

    # Amortization schedule table
    with st.expander("📋 View Full Amortization Schedule"):
        df = pd.DataFrame(schedule)
        df.columns = ['Period', 'Payment', 'Interest', 'Principal', 'Balance']
        df = df.round(2)

        # Format as currency
        df_display = df.copy()
        for col in ['Payment', 'Interest', 'Principal', 'Balance']:
            df_display[col] = df_display[col].apply(lambda x: f"${x:,.2f}")

        st.dataframe(df_display, use_container_width=True, height=400)

        # Download option
        csv = df.to_csv(index=False)
        st.download_button("⬇️ Download Schedule (CSV)", csv, "amortization_schedule.csv",
                           "text/csv", key="download_amort")

# =============================================================================
# TAB 7: XNPV/XIRR (Irregular Dates)
# =============================================================================
with tab7:
    st.markdown("## 📅 XNPV & XIRR")

    st.markdown("""
    > **For real-world cash flows that don't follow a neat schedule**

    Standard NPV and IRR assume equal time periods between cash flows.
    But real projects rarely work that way! XNPV and XIRR handle irregular timing.

    **When to use:**
    - 🏗️ Construction projects with milestone payments
    - 💼 Deals with uneven payment schedules
    - 📊 Actual historical cash flows
    - 🌍 International projects with varied timing
    """)

    st.markdown("---")

    num_cfs = st.slider("📝 Number of cash flows", min_value=2, max_value=12, value=5, key="xcf_num")

    # Default data
    default_dates = [date.today() + timedelta(days=i*180) for i in range(num_cfs)]
    default_amounts = [-100000] + [30000] * (num_cfs - 1)

    st.markdown("#### 💰 Enter Cash Flows with Dates")

    dates_list = []
    amounts_list = []

    # Create a cleaner input layout
    for i in range(num_cfs):
        cols = st.columns([1, 1, 2])
        with cols[0]:
            d = st.date_input(f"Date {i+1}", value=default_dates[i], key=f"xdate_{i}",
                              label_visibility="collapsed" if i > 0 else "visible")
            dates_list.append(d)
        with cols[1]:
            amt = st.number_input(f"Amount {i+1}",
                                   value=float(default_amounts[i] if i < len(default_amounts) else 0),
                                   step=1000.0, key=f"xamt_{i}",
                                   label_visibility="collapsed" if i > 0 else "visible",
                                   help="Negative for outflows, positive for inflows")
            amounts_list.append(amt)
        with cols[2]:
            if i == 0:
                st.markdown("&nbsp;")  # Spacer for header row
            # Show description
            if amt < 0:
                st.markdown(f"💸 *Outflow*")
            else:
                st.markdown(f"💰 *Inflow*")

    st.markdown("---")

    x_rate = st.slider("📊 Discount Rate for XNPV (%)", min_value=1, max_value=30, value=10, key="x_rate_slider")
    x_rate_decimal = x_rate / 100

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### 📊 Results")
        x_npv = xnpv(x_rate_decimal, amounts_list, dates_list)

        if x_npv > 0:
            st.success(f"**XNPV: ${x_npv:,.2f}** ✅")
        else:
            st.error(f"**XNPV: ${x_npv:,.2f}** ❌")

    with col2:
        st.markdown("#### &nbsp;")  # Spacer
        x_irr = xirr(amounts_list, dates_list)
        if x_irr is not None:
            if x_irr > x_rate_decimal:
                st.success(f"**XIRR: {x_irr*100:.2f}%** ✅")
            else:
                st.error(f"**XIRR: {x_irr*100:.2f}%** ❌")
        else:
            st.warning("XIRR could not be calculated")

    # Summary table
    st.markdown("---")
    st.markdown("#### 📋 Cash Flow Summary")
    df = pd.DataFrame({
        'Date': dates_list,
        'Cash Flow': [f"${x:,.0f}" for x in amounts_list],
        'Days from Start': [(d - dates_list[0]).days for d in dates_list],
        'Years from Start': [f"{(d - dates_list[0]).days / 365:.2f}" for d in dates_list]
    })
    st.dataframe(df, use_container_width=True)
