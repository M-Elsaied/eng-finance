# OREM 8363 Engineering Finance - Python Simulations

Interactive Streamlit web app with Python simulations for engineering finance concepts.

## Live Demo

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://eng-finance.streamlit.app)

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

Then open http://localhost:8501 in your browser.

## Project Structure

```
eng_finance/
├── app.py                    # Main Streamlit entry point
├── requirements.txt          # Dependencies
├── runtime.txt               # Python version for Streamlit Cloud
├── pages/                    # Streamlit multipage app
│   ├── 00_Study_Notes.py     # Course notes viewer
│   ├── 01_Math_for_Finance.py # PV, NPV, IRR, Annuities, Loans
│   └── 02_DCF_Analysis.py    # WACC, Beta, DCF, Monte Carlo
├── utils/                    # Reusable calculation modules
│   ├── time_value.py         # PV, FV, NPV, IRR functions
│   ├── bonds.py              # Bond pricing functions
│   ├── ratios.py             # Financial ratio calculations
│   └── visualizations.py     # Chart helpers
├── notes/                    # Weekly study notes
│   ├── week_01.md
│   ├── week_02.md
│   └── week_03.md
└── cheatsheets/              # Quick reference
    └── formulas.md           # All key formulas
```

## Available Modules

### Math for Finance
- Present Value calculator with timeline visualization
- Future Value (discrete vs continuous compounding)
- NPV calculator with editable cash flows
- IRR finder with NPV profile plot
- Annuity & Perpetuity calculator
- Loan amortization table generator
- XNPV/XIRR for irregular dates

### DCF Analysis & Cost of Capital
- **WACC Calculator**: Corporate vs Divisional WACC with full formula breakdown
- **Beta Analysis**: Unlever/relever betas using comparable companies
- **DCF Valuation**: 5-year projection model with terminal value
- **Sensitivity Analysis**: One-way and two-way sensitivity tables with heatmaps
- **Decision Flip**: Interactive demonstration of how WACC choice affects M&A decisions
- **Monte Carlo Simulation**: Probabilistic valuation with 10,000+ scenarios, tornado charts

### Study Notes
- Weekly lecture notes organized by topic
- Formula cheatsheets for exam prep

## Usage Notes

- **Rates**: Sliders show percentages (e.g., 6.8% WACC)
- **Cash flows**: Negative for outflows, positive for inflows
- **Periods**: Typically in years unless otherwise noted

## Dependencies

- streamlit
- numpy
- pandas
- plotly
- numpy-financial
- scipy
- statsmodels (optional, for trendlines)

## Case Study: Eaton Hydraulics

The DCF module is built around the Eaton Hydraulics case (selling to Danfoss for $3.3B), demonstrating:
- How WACC choice (6.8% corporate vs 8.7% divisional) flips the decision
- Beta unlevering/relevering from comparable companies
- Monte Carlo simulation for probabilistic valuations
