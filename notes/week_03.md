# Week 3: DCF Analysis & Cost of Capital (Eaton Case)

## Overview

This week introduces **Discounted Cash Flow (DCF) valuation** and how to build the **discount rate (WACC)** correctly. The core learning is understanding why input choices matter and how small changes can significantly impact investment decisions.

**Key Learning:** The discount rate must match the risk of the cash flows being discounted. Using the wrong discount rate can produce **opposite decisions**.

---

## 1) Case Setup: What Decision Are We Solving?

**Company:** Eaton (diversified industrial → "power management" transformation)

**Decision:** Should Eaton **accept Danfoss's $3.3B offer** for the **Hydraulics business**?

**Key twist:** The answer can flip depending on whether you discount cash flows using:
- **Corporate WACC** (reflects diversified, lower risk) → Value looks HIGH → Reject offer
- **Divisional WACC** (reflects hydraulics-only, higher risk) → Value looks LOW → Accept offer

---

## 2) Exhibit Map: How to Use Each Exhibit

### Core Financials
| Exhibit | Content | Use For |
|---------|---------|---------|
| **Exhibit 1** | Eaton Income Statement (2018–2019) | Profitability, margins, tax paid, D&A |
| **Exhibit 2** | Eaton Balance Sheet (2018–2019) + capital structure facts | Net debt, market cap, leverage ratios, credit rating A-/A |
| **Exhibit 3** | Segment financials | Focus: Hydraulics is small + weaker |

### Deal / Valuation Inputs
| Exhibit | Content | Use For |
|---------|---------|---------|
| **Exhibit 4** | Danfoss corporate + "Power Solutions" segment financials | Context for buyer fit |
| **Exhibit 5** | Hydraulics standalone DCF model (Excel) | Forecast FCFs + terminal value + sensitivity |
| **Exhibit 6** | Risk-free rates (Treasury yields) + credit-rating spreads + debt betas | WACC inputs by rating |
| **Exhibit 7** | Market Risk Premium estimates | Forward-looking vs historical MRP |
| **Exhibit 8A/8B** | Comparable firms | Equity betas + leverage ratios + business descriptions |

---

## 3) Why Hydraulics is a Candidate for Divestment

From **Exhibit 3 + lecture**, Hydraulics looks **less attractive** versus other segments:

| Metric | Hydraulics | Implication |
|--------|------------|-------------|
| % of total sales | ~12% | Small piece of portfolio |
| 2-year sales growth | 3% | Low growth |
| Operating margin | Lower vs stronger segments | Weaker profitability |
| Cyclicality | More cyclical/volatile | Doesn't fit "power management" strategy |

**Eaton's stated portfolio strategy:** Reduce cyclicality/volatility; Hydraulics described as more cyclical than Electrical segments.

---

## 4) Valuation Engine: Free Cash Flow + Terminal Value

### 4.1 Free Cash Flow Definition

```
FCF = EBIAT + D&A − ΔNWC − CapEx
```

Where:
- **EBIAT** = EBIT × (1 − tax rate) — Earnings Before Interest After Taxes
- **D&A** = Depreciation & Amortization (add back non-cash expense)
- **ΔNWC** = Change in Net Working Capital (subtract if increasing)
- **CapEx** = Capital Expenditures (subtract investment)

### 4.2 Terminal Value (Growing Perpetuity)

Operations continue beyond the explicit forecast period, so you **must** compute terminal value:

```
TV = FCF_t × (1 + g) / (WACC - g)
```

Where:
- **FCF_t** = Final year forecasted free cash flow
- **g** = Perpetual growth rate (typically 2-3%, should not exceed long-term GDP growth)
- **WACC** = Discount rate

---

## 5) WACC Formula

```
WACC = (D/V) × Rd × (1 - τ) + (E/V) × Re
```

**Key inputs (lecture choices):**
- **Tax rate (τ):** 12.5% (Irish rate used in case/model)
- **Target capital structure:** D/V = 20%, E/V = 80% (market value target)
- **Returns estimated via CAPM:**
  ```
  R = Rf + β × MRP
  ```

---

## 6) Corporate WACC: "Low Because Diversified"

### 6.1 Cost of Debt (Corporate)

Multiple plausible methods emphasized in lecture:
- CAPM approach with debt beta for A-/A/BBB range (middle used = **βD ≈ 0.07**)
- Sensitivity based on choosing **10-year vs 30-year** risk-free rate
- Spread/regression method (example result ~94 bps spread over 10Y)

**Takeaway:** You get a **range** for cost of debt; you should test sensitivity.

### 6.2 Cost of Equity (Corporate)

| Input | Value | Rationale |
|-------|-------|-----------|
| Risk-free rate | 30-year Treasury (2.39%) | Long-lived firm logic |
| Equity beta | βE = 1.09 | From comps table |
| Market Risk Premium | 5% | Historical average |

```
Re = 2.39% + 1.09 × 5% = 7.84%
```

### 6.3 Corporate WACC Result

**Corporate WACC ≈ 6.8%**

Using this discount rate in Exhibit 5 DCF model:
- **NPV of Hydraulics ≈ $3.78B**
- Offer: **$3.3B**
- Offer looks like a **~15% discount**

**Interpretation:** If you (wrongly) treat Hydraulics as having the same low risk as the diversified corporation, the offer looks too low.

---

## 7) Why We Didn't Start with Divisional WACC

**Question asked in class:** Why not use division WACC immediately?

**Professor's answer:**
- **Data availability bias:** Corporate numbers are easier to observe (public, clean)
- Divisional WACC requires:
  - Picking **pure-play comparables**
  - Assumptions for division-specific risk (especially equity beta)
  - Many relevant hydraulics firms are private or don't have full data

**Study takeaway:** Corporate WACC is often computed first as a "baseline," but it can be misleading.

---

## 8) Divisional WACC: "Higher Because Less Diversified / More Cyclical"

### 8.1 Capital Structure Weights

- Comparables show net debt/value ~16–18% (median ~17%)
- Eaton corporate target ~20% is not far off
- **Keep D/V ≈ 20%** as reasonable

### 8.2 Divisional Cost of Debt

Hydraulics division is treated as riskier than whole Eaton:
- Use higher debt beta assumption: **βD = 0.10** for the division
- Using 30Y Rf (2.39%), MRP (5%):

```
Rd = 2.39% + 0.10 × 5% = 2.89%
```

### 8.3 Divisional Cost of Equity (The Hard Part)

Because the division isn't traded, infer risk from **comparables**:

| Comparable | Description |
|------------|-------------|
| Parker Hannifin | Diversified |
| Enerpac | Hydraulic/mechanical tools |
| **Helios** | Best comparable (~80% sales from hydraulics) |

**Process:**
1. Use comparables' equity betas + leverage to compute **asset beta**
2. Choose approach: median, average, or best single comparable (Helios)
3. **Re-lever** to get division equity beta using chosen debt beta + target D/V

**Lecture conclusion:**
- Division equity beta ends up around **βE ≈ 1.56–1.58**
- Then:
```
Re = 2.39% + 1.58 × 5% = 10.29%
```

### 8.4 Divisional WACC Result

Plugging into WACC with D/V 20%, E/V 80%, τ 12.5%:

**Divisional WACC ≈ 8.7%**

---

## 9) The Recommendation Flip (Core Learning Objective)

| Scenario | WACC | Hydraulics Value | vs $3.3B Offer | Decision |
|----------|------|------------------|----------------|----------|
| **Corporate WACC** | 6.8% | $3.78B | 15% discount | **Reject / Negotiate** |
| **Divisional WACC** | 8.7% | $2.71B | 18% premium | **Accept** |

**Key takeaway (explicit in lecture):**
Using the wrong discount rate can produce **opposite decisions**.

---

## 10) Why Danfoss Offer Might Differ from Eaton's Estimate

Three main explanations discussed in class:

1. **Low-ball offer** — Knowing Eaton wants to sell
2. **Different cash flow assumptions** — Danfoss forecasts lower margins/growth
3. **Different discount rate** — Danfoss uses higher required return

---

## 11) Sensitivity Analysis

### 11.1 One-Way Sensitivity (Vary 1 Variable)

Example: Vary only discount rate → NPV curve (seen in Exhibit 5 chart/Excel)

### 11.2 Two-Way Tables (Vary 2 Variables)

Common pairs:
- Revenue growth × operating margin
- Terminal growth rate × operating margin
- WACC × terminal growth rate

### 11.3 Beyond Two-Way

Yes, you can vary many parameters via:
- Scenario manager / multiple cases
- Monte Carlo simulation

But visualization becomes harder than a 2D table.

**Exam mindset:** Don't trust one point estimate—show whether your decision is robust.

---

## 12) Formulas Quick Reference

| Formula | Expression |
|---------|------------|
| **FCF** | EBIAT + D&A − ΔNWC − CapEx |
| **EBIAT** | EBIT × (1 − τ) |
| **Terminal Value** | FCF × (1+g) / (WACC − g) |
| **WACC** | (D/V) × Rd × (1−τ) + (E/V) × Re |
| **Re (CAPM)** | Rf + βe × MRP |
| **Rd (CAPM)** | Rf + βd × MRP |
| **Unlevered Beta** | βL / [1 + (1−τ)(D/E)] |
| **Relevered Beta** | βU × [1 + (1−τ)(D/E)] |

---

## 13) Key Numbers to Remember (Eaton Case)

### Inputs
| Input | Corporate | Divisional |
|-------|-----------|------------|
| D/V | 20% | 20% |
| E/V | 80% | 80% |
| Tax rate (τ) | 12.5% | 12.5% |
| Risk-free rate (30Y) | 2.39% | 2.39% |
| Debt beta (βd) | 0.07 | 0.10 |
| Equity beta (βe) | 1.09 | 1.56–1.58 |
| MRP | 5% | 5% |

### Results
| Metric | Corporate | Divisional |
|--------|-----------|------------|
| Cost of Equity (Re) | ~7.84% | ~10.29% |
| Cost of Debt (Rd) | ~2.74% | ~2.89% |
| **WACC** | **6.8%** | **8.7%** |
| Hydraulics Value | $3.78B | $2.71B |
| vs $3.3B Offer | 15% discount | 18% premium |
| **Decision** | **Reject** | **Accept** |

---

## 14) Credit Spread Interpolation (Notches Method)

When a company's rating falls between two benchmarks, interpolate:

```
Spread(A-) = Spread(A) + (1/3) × [Spread(BBB) - Spread(A)]
```

**Rationale:** Credit ratings have "notches" between major grades:
- A → A- → BBB+ → BBB (3 notches from A to BBB)
- A- is 1/3 of the way from A to BBB

**Example from Eaton Case:**
- If A spread = 76 bp and BBB spread = 129 bp
- A- spread = 76 + (1/3)(129 - 76) = 76 + 17.67 ≈ **94 bp**

---

## 15) What to Memorize (High-Yield for Exams)

1. **FCF formula** and what each term represents
2. **Growing perpetuity** terminal value formula
3. **WACC formula** and why debt is after-tax
4. **Corporate vs divisional WACC:**
   - Corporate lower due to diversification
   - Divisional higher due to concentrated cyclical risk
5. **Comparable-company logic:**
   - Use comparables to infer **asset beta**, then re-lever to division equity beta
6. **How the offer decision flips** (6.8% → reject; 8.7% → accept)
7. **Sensitivity analysis is mandatory** because assumptions drive conclusions

---

## Common Pitfalls

1. **Using book values instead of market values** for capital structure weights
2. **Using current capital structure** instead of target/forward-looking structure
3. **Mismatching risk-free rate maturity** with cash flow duration
4. **Applying corporate WACC to divisions** with different risk profiles
5. **Forgetting to unlever/relever betas** when using comparables
6. **Using inconsistent tax rates** across the model
7. **Ignoring credit rating nuances** — interpolate when between ratings
8. **Terminal value dominance** — check that TV isn't an unreasonable % of total value

---

## Discussion Prep

### Quantitative Insight

The choice of WACC methodology (corporate vs divisional) changes Hydraulics' enterprise value from $3.78B to $2.71B — a difference of over $1 billion (28%). In the context of a $3.3B transaction, this is the difference between "bad deal" and "good deal."

### Judgment/Ethics Insight

When presenting a DCF valuation to Eaton's board:
- **Transparency:** Clearly disclose methodology and key assumptions
- **Sensitivity analysis:** Show how conclusions change under different assumptions
- **Objectivity:** Avoid selecting inputs to achieve a predetermined outcome
- **Professional skepticism:** Question whether the discount rate truly reflects Hydraulics' risk

---

## Skills Checklist

By the end of this week, you should be able to:

- [ ] Write the WACC formula and define every term
- [ ] Compute credit spread via "notches" interpolation
- [ ] Calculate Rd via CAPM and credit spread methods
- [ ] Calculate Re via CAPM
- [ ] Compute WACC from component inputs
- [ ] Explain why corporate vs divisional WACC matters
- [ ] Describe when to use asset beta vs equity beta
- [ ] Unlever a comparable's beta and relever to target capital structure
- [ ] Perform one-way and two-way sensitivity analysis
- [ ] Explain how the Eaton decision flips based on WACC choice
- [ ] Run Monte Carlo simulation and interpret results

---

## Monte Carlo Simulation in DCF Valuation

### Why Use Monte Carlo?

Traditional DCF analysis has a fundamental problem: **false precision**. When you present a single-point estimate like "$3.78 billion," it implies a level of certainty that doesn't exist. Every input in your model is uncertain:

| Input | Your Estimate | Reality |
|-------|---------------|---------|
| WACC | 8.7% | Could be 7.5% to 10% |
| Revenue Growth | 2% | Could be 1% to 4% |
| EBIT Margin | 9.5% | Could be 8% to 11% |
| Terminal Growth | 2% | Could be 1.5% to 2.5% |

**Monte Carlo simulation acknowledges this uncertainty explicitly** by running thousands of scenarios with randomly sampled inputs, producing a **distribution of possible values** rather than a single point estimate.

### The Problem with Point Estimates

Consider the Eaton case:
- Corporate WACC (6.8%) → Value = $3.78B → **REJECT** the $3.3B offer
- Divisional WACC (8.7%) → Value = $2.71B → **ACCEPT** the $3.3B offer

Which is right? The honest answer is: **we don't know exactly**. The true WACC is somewhere in a range, not a precise number. Monte Carlo lets us say:

> "Given our uncertainty about inputs, there's a **65% probability** the fair value exceeds $3.3B."

This is much more honest and useful for decision-making than a single point estimate.

### How Monte Carlo Works

**Step 1: Define Input Distributions**

For each uncertain input, specify a reasonable range:
```
WACC:           Uniform(6.0%, 9.5%)
Revenue Growth: Uniform(1.0%, 3.0%)
EBIT Margin:    Uniform(8.0%, 11.0%)
Terminal Growth: Uniform(1.5%, 2.5%)
```

**Step 2: Random Sampling**

For each simulation:
1. Randomly pick a value for each input from its distribution
2. Calculate enterprise value using those inputs
3. Store the result

**Step 3: Repeat Many Times**

Run 10,000+ simulations to build a distribution of possible values.

**Step 4: Analyze the Distribution**

- **Mean/Median**: Central tendency of value
- **Standard Deviation**: How spread out the values are
- **Percentiles**: P10 = "10% chance value is below this"
- **P(Value > Offer)**: Key decision metric

### Interpreting Monte Carlo Results

| Metric | What It Tells You |
|--------|-------------------|
| **Mean** | Average of all simulated values |
| **Median** | Middle value (50th percentile) |
| **Std Dev** | How much uncertainty exists |
| **P10/P90** | 80% confidence interval |
| **P(Value > Offer)** | Probability the offer undervalues the asset |

**Decision Framework:**

| P(Value > Offer) | Interpretation | Recommendation |
|------------------|----------------|----------------|
| > 80% | Offer is almost certainly too low | Strong REJECT |
| 60-80% | Offer is likely below fair value | Lean REJECT |
| 40-60% | True value is highly uncertain | More analysis needed |
| 20-40% | Offer is likely above fair value | Lean ACCEPT |
| < 20% | Offer is almost certainly generous | Strong ACCEPT |

### Tornado Charts: Finding What Matters

A **tornado chart** shows which inputs have the largest impact on valuation uncertainty by calculating the **correlation** between each input and the output value.

**How to Read:**
- **Longer bars** = More sensitive inputs (focus your analysis here)
- **Positive correlation (green)** = Higher input → Higher value
- **Negative correlation (red)** = Higher input → Lower value

**Typical Findings in DCF:**
1. **WACC** usually has the largest impact (negative correlation)
2. **Terminal growth** often has second-largest impact (positive)
3. **EBIT margin** affects near-term cash flows significantly
4. **D&A and CapEx** often have smaller impacts (they partially offset)

### Why Monte Carlo Beats Traditional Sensitivity Analysis

| Feature | Two-Way Tables | Monte Carlo |
|---------|----------------|-------------|
| Variables varied | 2 at a time | All simultaneously |
| Interactions | Missed | Captured |
| Output | Grid of values | Full distribution |
| Probability | Not provided | Explicitly calculated |
| Decision support | "Value ranges from X to Y" | "65% chance value > offer" |

### Practical Tips for Monte Carlo

1. **Choose reasonable ranges** — Garbage in, garbage out. Use historical data, analyst estimates, or management guidance to set realistic bounds.

2. **Use uniform distributions for simplicity** — Unless you have strong reason to believe inputs are normally distributed or skewed.

3. **Run enough simulations** — 10,000 is usually sufficient for stable results. More doesn't hurt.

4. **Check for impossible combinations** — Ensure WACC > terminal growth in every simulation.

5. **Don't over-interpret small differences** — If P(Value > Offer) is 52% vs 48%, the decision is genuinely uncertain.

6. **Present the distribution, not just the mean** — The whole point is showing uncertainty, so show the histogram.

### Monte Carlo in the Eaton Case

If we run Monte Carlo with:
- WACC: 6.0% to 9.5% (spanning corporate to divisional)
- Margin: 8.0% to 11.0%
- Growth: 1.0% to 3.0%
- Terminal growth: 1.5% to 2.5%

We might find:
- Mean value: ~$3.1B
- P(Value > $3.3B): ~45%

**Interpretation:** The decision is genuinely close. If you believe divisional WACC is more appropriate (narrowing to 8-10%), P(Value > $3.3B) drops to ~25%, supporting ACCEPT. If you believe corporate WACC is appropriate (6-8%), P(Value > $3.3B) rises to ~70%, supporting REJECT.

This is more honest than pretending we know the answer is exactly $3.78B or $2.71B.

---

## Python Connection

The **DCF Analysis** module (`pages/02_DCF_Analysis.py`) implements:

| Tab | Features |
|-----|----------|
| **WACC Calculator** | Step-by-step WACC with corporate/divisional toggle |
| **Beta Analysis** | Unlever/relever comparable betas visually |
| **DCF Valuation** | Full 5-year FCF model with terminal value |
| **Sensitivity Analysis** | One-way and two-way heatmaps |
| **Decision Flip** | Side-by-side corporate vs divisional comparison |
| **Monte Carlo** | Full probabilistic simulation with tornado charts |

**Math for Finance** module covers foundational concepts:
- Present Value / NPV calculations
- Discount rate sensitivity (NPV Profile chart)
- Perpetuity formulas (Gordon Growth in Perpetuities tab)

### Coverage Status: ✅ COMPLETE
Run `streamlit run app.py` and navigate to **DCF Analysis** to use all tools.
