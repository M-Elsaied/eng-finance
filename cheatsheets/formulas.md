# Engineering Finance Formula Cheatsheet

## Time Value of Money

### Present Value
```
PV = FV / (1 + r)^n
```
- FV = Future Value
- r = discount rate per period
- n = number of periods

### Future Value
```
FV = PV × (1 + r)^n                    # Discrete
FV = PV × e^(r×n)                      # Continuous
```

### Net Present Value
```
NPV = Σ CF_t / (1 + r)^t   for t = 0 to n
```
**Excel trap:** `=CF0 + NPV(rate, CF1:CFn)` — Excel NPV starts at t=1

### Internal Rate of Return
IRR is the rate r where NPV = 0
```
0 = Σ CF_t / (1 + IRR)^t
```

---

## Annuities & Perpetuities

### Annuity PV (Ordinary)
```
PV = PMT × [(1 - (1+r)^-n) / r]
```

### Annuity FV (Ordinary)
```
FV = PMT × [((1+r)^n - 1) / r]
```

### Annuity Due
Multiply ordinary annuity result by (1 + r)

### Perpetuity
```
PV = PMT / r
```

### Growing Perpetuity (Gordon Growth)
```
PV = PMT / (r - g)
```
**Requirement:** g < r

---

## Loan Amortization

### Payment Calculation
```
PMT = PV × [r / (1 - (1+r)^-n)]
```

### Interest Portion (period t)
```
Interest_t = Balance_{t-1} × r
```

### Principal Portion (period t)
```
Principal_t = PMT - Interest_t
```

---

## Bond Valuation

### Bond Price
```
Price = Σ(Coupon / (1+y)^t) + Face / (1+y)^n
```
- y = yield to maturity (per period)
- For semi-annual: use y/2 and n×2

### Current Yield
```
Current Yield = Annual Coupon / Price
```

### Macaulay Duration
```
D = Σ[t × PV(CF_t)] / Price
```

### Modified Duration
```
D_mod = D_mac / (1 + y)
```

### Price Change Estimate
```
ΔP/P ≈ -D_mod × Δy + 0.5 × Convexity × (Δy)^2
```

---

## Cost of Capital

### CAPM (Cost of Equity)
```
Re = Rf + βe × MRP
```
- Rf = risk-free rate (10y or 30y Treasury)
- βe = equity beta (systematic risk)
- MRP = market risk premium (typically ~5%)

### Cost of Debt (Two Methods)

**Method 1: CAPM-style**
```
Rd = Rf + βd × MRP
```
- βd = debt beta (typically 0.05-0.10 for investment grade)

**Method 2: Credit Spread**
```
Rd = Rf + Credit Spread
```

### Credit Spread Interpolation (Notches)
```
Spread(A-) = Spread(A) + (1/3) × [Spread(BBB) - Spread(A)]
```
- A- is 1/3 of the way from A to BBB
- Ratings sequence: A → A- → BBB+ → BBB

### WACC
```
WACC = (1 - T) × Rd × (D/V) + Re × (E/V)
```
- E = market value of equity
- D = market value of debt
- V = E + D
- T = corporate tax rate
- Use **target** (forward-looking) capital structure

### Unlevered Beta (Asset Beta)
```
β_u = β_L / [1 + (1-T) × (D/E)]
```

### Relevered Beta
```
β_L = β_u × [1 + (1-T) × (D/E)]
```

### Key WACC Guidelines
- Use **market values**, not book values
- Use **target** capital structure, not current
- Match **risk-free rate maturity** to cash flow duration
- **Corporate vs Divisional WACC**: Division may have different risk

---

## Financial Ratios

### Liquidity
```
Current Ratio = Current Assets / Current Liabilities
Quick Ratio = (Current Assets - Inventory) / Current Liabilities
```

### Profitability
```
ROE = Net Income / Equity
ROA = Net Income / Total Assets
ROIC = NOPAT / Invested Capital
```

### DuPont Analysis
```
ROE = (Net Income/Sales) × (Sales/Assets) × (Assets/Equity)
    = Net Margin × Asset Turnover × Equity Multiplier
```

### Leverage
```
D/E = Total Debt / Equity
Interest Coverage = EBIT / Interest Expense
```

---

## DCF Valuation

### Enterprise Value
```
EV = PV(FCF) + PV(Terminal Value)
```

### Free Cash Flow
```
FCF = NOPAT + D&A - CapEx - ΔNWC
    = EBIT(1-T) + D&A - CapEx - ΔNWC
```

### Terminal Value (Gordon Growth)
```
TV = FCF_n × (1+g) / (WACC - g)
```

### Terminal Value (Exit Multiple)
```
TV = EBITDA_n × Exit Multiple
```

---

## Options

### Call Payoff
```
Payoff = max(S - K, 0)
Profit = Payoff - Premium
```

### Put Payoff
```
Payoff = max(K - S, 0)
Profit = Payoff - Premium
```

### Put-Call Parity
```
C + PV(K) = P + S
```

### Black-Scholes (Call)
```
C = S × N(d1) - K × e^(-rT) × N(d2)

d1 = [ln(S/K) + (r + σ²/2)T] / (σ√T)
d2 = d1 - σ√T
```

---

## Project Finance

### Debt Service Coverage Ratio (DSCR)
```
DSCR = Cash Available for Debt Service / Debt Service
```
- DSCR > 1.0 required (typically 1.2-1.5 minimum)

### Loan Life Coverage Ratio (LLCR)
```
LLCR = NPV(CFADS over loan life) / Outstanding Debt
```

---

## Monte Carlo Simulation

### Purpose
Transform single-point DCF estimates into probability distributions by running thousands of scenarios with randomly sampled inputs.

### Key Statistics
```
Mean = Σ(values) / n
Std Dev = √[Σ(value - mean)² / n]
P(Value > X) = count(values > X) / n
```

### Percentiles
- **P10**: 10% of values fall below this (pessimistic)
- **P50**: Median (50th percentile)
- **P90**: 90% of values fall below this (optimistic)
- **P10-P90 range**: 80% confidence interval

### Correlation (for Tornado Charts)
```
ρ = Σ[(xi - x̄)(yi - ȳ)] / [√Σ(xi - x̄)² × √Σ(yi - ȳ)²]
```
- ρ > 0: Positive correlation (higher input → higher value)
- ρ < 0: Negative correlation (higher input → lower value)
- |ρ| closer to 1: Stronger relationship

### Decision Framework

| P(Value > Offer) | Recommendation |
|------------------|----------------|
| > 80% | Strong REJECT |
| 60-80% | Lean REJECT |
| 40-60% | Uncertain |
| 20-40% | Lean ACCEPT |
| < 20% | Strong ACCEPT |

### Typical DCF Sensitivities (by correlation magnitude)
1. **WACC** (negative) — Usually largest impact
2. **Terminal Growth** (positive)
3. **EBIT Margin** (positive)
4. **Revenue Growth** (positive)
5. **CapEx/D&A** (mixed, often offsetting)
