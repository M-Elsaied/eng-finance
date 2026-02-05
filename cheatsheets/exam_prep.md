# Exam Prep Notes — OREM 8363 Engineering Finance

## Exam Overview
- **Timing:** Around Week 11/12
- **Format:** Individual, online
- **Weight:** 15 points
- **Key Topic:** WACC and related valuation fundamentals

---

## Priority Topics (in order)

### 1. Time Value of Money Mechanics
- [ ] PV / FV calculations
- [ ] NPV (remember Excel starts at t=1)
- [ ] IRR (know when multiple IRRs exist)
- [ ] Annuities vs perpetuities
- [ ] Loan amortization tables

### 2. DCF Modeling
- [ ] Free Cash Flow calculation
- [ ] Terminal value (both methods)
- [ ] Sensitivity analysis interpretation
- [ ] WACC as discount rate

### 3. Cost of Capital
- [ ] CAPM formula and components
- [ ] WACC calculation
- [ ] Beta: levered vs unlevered
- [ ] When to use which discount rate

### 4. Bond Pricing
- [ ] Price vs YTM relationship (inverse)
- [ ] Duration and its meaning
- [ ] Credit spreads / default risk premium
- [ ] Current yield vs YTM

### 5. Capital Structure
- [ ] Debt vs equity tradeoffs
- [ ] Tax shield benefits
- [ ] Financial distress costs
- [ ] Optimal capital structure concept

---

## Common Exam Mistakes to Avoid

### NPV/IRR
- Excel's NPV function starts at t=1, not t=0
- Multiple IRRs when cash flows change sign multiple times
- IRR assumes reinvestment at IRR rate (not always realistic)

### WACC
- Use **market values**, not book values, for weights
- After-tax cost of debt: Rd × (1-T)
- Don't forget to relever beta when changing capital structure

### DCF
- Terminal value often dominates — check reasonableness
- Gordon Growth requires g < WACC
- FCF is **after tax** but **before financing**

### Bonds
- Semi-annual coupons: divide rate and coupon by 2, multiply periods by 2
- Price and yield move inversely
- Duration is longer for lower coupons

---

## Quick Reference: Key Formulas

### Must Memorize
```
NPV = CF0 + Σ CF_t/(1+r)^t

WACC = (E/V)×Re + (D/V)×Rd×(1-T)

CAPM: Re = Rf + β(Rm - Rf)

Gordon Growth TV = FCF×(1+g)/(WACC-g)

Bond Price = Σ C/(1+y)^t + F/(1+y)^n
```

### Know How to Apply
```
FCF = EBIT(1-T) + D&A - CapEx - ΔNWC

β_unlevered = β_levered / [1 + (1-T)(D/E)]

Duration price change: ΔP/P ≈ -D_mod × Δy
```

---

## Case Study Themes

### Eaton Corporation
- DCF valuation framework
- WACC calculation
- Sensitivity to discount rate

### Boeing (builds on Eaton)
- Similar DCF approach
- Compare valuations

### Alibaba
- Bond issuance decision
- Pricing and timing

### WorldCom
- Default risk premium
- Credit analysis

### Paramount/Anandam
- Optimal capital structure
- Financial ratios analysis

---

## Study Strategy

### Week Before Exam
1. Review all formula sheets
2. Redo key calculations from cases
3. Practice NPV/IRR/WACC problems
4. Review common mistakes list

### Day Before
1. Light review of formulas
2. Get good sleep
3. Prepare calculator/Excel

### During Exam
1. Read questions carefully
2. Show work for partial credit
3. Check units (annual vs periodic rates)
4. Sanity check answers

---

## Practice Problems

### NPV/IRR
Given: Initial investment $100,000, cash flows of $30,000/year for 5 years, discount rate 10%
- Calculate NPV
- Calculate IRR
- Should you accept?

### WACC
Given: E = $500M, D = $200M, Re = 12%, Rd = 6%, T = 25%
- Calculate WACC
- What happens to WACC if debt increases?

### Bond Pricing
Given: $1,000 face, 6% coupon (semi-annual), 5 years to maturity, YTM = 8%
- Calculate bond price
- Is it trading at premium or discount?

### DCF
Given: Year 5 FCF = $50M, WACC = 10%, Terminal growth = 3%
- Calculate terminal value
- What's the PV of terminal value?
