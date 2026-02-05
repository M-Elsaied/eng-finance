"""
Visualization Helpers for Finance Charts
"""

import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd
from typing import List, Optional


def create_cash_flow_timeline(cash_flows: List[float], periods: Optional[List[int]] = None,
                               title: str = "Cash Flow Timeline") -> go.Figure:
    """
    Create a visual timeline of cash flows.
    """
    if periods is None:
        periods = list(range(len(cash_flows)))

    colors = ['green' if cf >= 0 else 'red' for cf in cash_flows]

    fig = go.Figure()

    # Timeline
    fig.add_trace(go.Scatter(
        x=periods,
        y=[0] * len(periods),
        mode='lines',
        line=dict(color='gray', width=2),
        showlegend=False
    ))

    # Cash flow bars
    fig.add_trace(go.Bar(
        x=periods,
        y=cash_flows,
        marker_color=colors,
        name='Cash Flow',
        text=[f"${cf:,.0f}" for cf in cash_flows],
        textposition='outside'
    ))

    fig.update_layout(
        title=title,
        xaxis_title="Period",
        yaxis_title="Cash Flow ($)",
        showlegend=False
    )

    return fig


def create_npv_profile(rates: np.ndarray, npvs: np.ndarray,
                       irr: Optional[float] = None,
                       title: str = "NPV Profile") -> go.Figure:
    """
    Create NPV profile chart showing NPV vs discount rate.
    """
    fig = go.Figure()

    # NPV line
    fig.add_trace(go.Scatter(
        x=rates * 100,
        y=npvs,
        mode='lines',
        name='NPV',
        line=dict(color='blue', width=2)
    ))

    # Zero line
    fig.add_hline(y=0, line_dash="dash", line_color="gray")

    # IRR point
    if irr is not None and not np.isnan(irr):
        fig.add_trace(go.Scatter(
            x=[irr * 100],
            y=[0],
            mode='markers',
            name=f'IRR = {irr*100:.2f}%',
            marker=dict(size=12, color='red')
        ))

    fig.update_layout(
        title=title,
        xaxis_title="Discount Rate (%)",
        yaxis_title="NPV ($)",
        legend=dict(yanchor="top", y=0.99, xanchor="right", x=0.99)
    )

    return fig


def create_amortization_chart(schedule: List[dict],
                              title: str = "Loan Amortization") -> go.Figure:
    """
    Create stacked area chart showing principal vs interest over time.
    """
    df = pd.DataFrame(schedule)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df['period'],
        y=df['principal'],
        fill='tozeroy',
        name='Principal',
        line=dict(color='blue')
    ))

    fig.add_trace(go.Scatter(
        x=df['period'],
        y=df['interest'],
        fill='tozeroy',
        name='Interest',
        line=dict(color='orange')
    ))

    fig.update_layout(
        title=title,
        xaxis_title="Payment Period",
        yaxis_title="Amount ($)"
    )

    return fig


def create_amortization_balance_chart(schedule: List[dict],
                                       title: str = "Loan Balance Over Time") -> go.Figure:
    """
    Create line chart showing remaining balance over time.
    """
    df = pd.DataFrame(schedule)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=df['period'],
        y=df['balance'],
        mode='lines',
        name='Remaining Balance',
        line=dict(color='blue', width=2),
        fill='tozeroy'
    ))

    fig.update_layout(
        title=title,
        xaxis_title="Payment Period",
        yaxis_title="Balance ($)"
    )

    return fig


def create_sensitivity_heatmap(discount_rates: List[float], growth_rates: List[float],
                                values: np.ndarray, title: str = "Sensitivity Analysis",
                                value_label: str = "Value") -> go.Figure:
    """
    Create heatmap for sensitivity analysis.
    """
    fig = go.Figure(data=go.Heatmap(
        z=values,
        x=[f"{g*100:.1f}%" for g in growth_rates],
        y=[f"{d*100:.1f}%" for d in discount_rates],
        colorscale='RdYlGn',
        text=[[f"${v:,.0f}" for v in row] for row in values],
        texttemplate="%{text}",
        textfont={"size": 10},
        colorbar=dict(title=value_label)
    ))

    fig.update_layout(
        title=title,
        xaxis_title="Growth Rate",
        yaxis_title="Discount Rate"
    )

    return fig


def create_bond_price_yield_curve(yields: np.ndarray, prices: np.ndarray,
                                   current_ytm: Optional[float] = None,
                                   current_price: Optional[float] = None,
                                   title: str = "Bond Price vs Yield") -> go.Figure:
    """
    Create bond price-yield relationship chart.
    """
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=yields * 100,
        y=prices,
        mode='lines',
        name='Price-Yield Curve',
        line=dict(color='blue', width=2)
    ))

    if current_ytm is not None and current_price is not None:
        fig.add_trace(go.Scatter(
            x=[current_ytm * 100],
            y=[current_price],
            mode='markers',
            name=f'Current: YTM={current_ytm*100:.2f}%',
            marker=dict(size=12, color='red')
        ))

    fig.update_layout(
        title=title,
        xaxis_title="Yield to Maturity (%)",
        yaxis_title="Bond Price ($)"
    )

    return fig


def create_option_payoff(strike: float, premium: float, option_type: str,
                         position: str, price_range: tuple = None,
                         title: str = None) -> go.Figure:
    """
    Create option payoff diagram.

    option_type: 'call' or 'put'
    position: 'long' or 'short'
    """
    if price_range is None:
        price_range = (strike * 0.5, strike * 1.5)

    prices = np.linspace(price_range[0], price_range[1], 100)

    if option_type.lower() == 'call':
        if position.lower() == 'long':
            payoffs = np.maximum(prices - strike, 0) - premium
        else:  # short
            payoffs = -(np.maximum(prices - strike, 0) - premium)
    else:  # put
        if position.lower() == 'long':
            payoffs = np.maximum(strike - prices, 0) - premium
        else:  # short
            payoffs = -(np.maximum(strike - prices, 0) - premium)

    fig = go.Figure()

    # Payoff line
    fig.add_trace(go.Scatter(
        x=prices,
        y=payoffs,
        mode='lines',
        name='Payoff',
        line=dict(color='blue', width=2)
    ))

    # Zero line
    fig.add_hline(y=0, line_dash="dash", line_color="gray")

    # Strike price line
    fig.add_vline(x=strike, line_dash="dash", line_color="red",
                  annotation_text=f"Strike: ${strike:.0f}")

    if title is None:
        title = f"{position.capitalize()} {option_type.capitalize()} Payoff (K=${strike:.0f}, Premium=${premium:.2f})"

    fig.update_layout(
        title=title,
        xaxis_title="Stock Price at Expiration ($)",
        yaxis_title="Profit/Loss ($)"
    )

    return fig


def create_wacc_waterfall(components: dict, title: str = "WACC Components") -> go.Figure:
    """
    Create waterfall chart for WACC components.
    """
    labels = list(components.keys())
    values = list(components.values())

    # Calculate cumulative for waterfall
    measure = ['relative'] * (len(values) - 1) + ['total']

    fig = go.Figure(go.Waterfall(
        name="WACC",
        orientation="v",
        measure=measure,
        x=labels,
        y=values,
        connector={"line": {"color": "rgb(63, 63, 63)"}},
        text=[f"{v*100:.2f}%" for v in values],
        textposition="outside"
    ))

    fig.update_layout(
        title=title,
        yaxis_title="Rate (%)",
        showlegend=False
    )

    return fig


def create_capital_structure_chart(debt: float, equity: float,
                                    title: str = "Capital Structure") -> go.Figure:
    """
    Create pie chart for capital structure.
    """
    total = debt + equity

    fig = go.Figure(data=[go.Pie(
        labels=['Debt', 'Equity'],
        values=[debt, equity],
        hole=0.4,
        marker_colors=['#ff6b6b', '#4ecdc4'],
        textinfo='label+percent',
        textposition='outside'
    )])

    fig.update_layout(
        title=title,
        annotations=[dict(text=f'Total<br>${total:,.0f}', x=0.5, y=0.5,
                         font_size=14, showarrow=False)]
    )

    return fig


def create_dcf_waterfall(fcf_values: List[float], terminal_value: float,
                          discount_rate: float, title: str = "DCF Valuation") -> go.Figure:
    """
    Create waterfall chart showing DCF components.
    """
    labels = [f"Year {i+1}" for i in range(len(fcf_values))] + ["Terminal Value", "Enterprise Value"]

    # Discount each component
    discounted = []
    for i, fcf in enumerate(fcf_values):
        discounted.append(fcf / ((1 + discount_rate) ** (i + 1)))
    discounted.append(terminal_value / ((1 + discount_rate) ** len(fcf_values)))

    total_ev = sum(discounted)

    measure = ['relative'] * len(discounted) + ['total']
    values = discounted + [0]  # Last value is calculated

    fig = go.Figure(go.Waterfall(
        orientation="v",
        measure=measure,
        x=labels,
        y=discounted + [total_ev],
        connector={"line": {"color": "rgb(63, 63, 63)"}},
        text=[f"${v:,.0f}" for v in discounted + [total_ev]],
        textposition="outside"
    ))

    fig.update_layout(
        title=title,
        yaxis_title="Value ($)",
        showlegend=False
    )

    return fig
