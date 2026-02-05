# OREM 8363 (Engineering Finance) — Shareable Study Notes Pack (Spring 2026)

These study notes combine:
- **Class/meeting notes** (what to prioritize, what's coming, how to succeed)
- The official **syllabus + tentative outline**
- Week 2 reading/lecture: **Benninga & Mofkadi (Financial Modeling, 5th ed), Chapter 1 — Basic Financial Analysis**

> Goal: a clean, GitHub-friendly set of notes classmates can review, improve, and reuse.

---

## Table of Contents
1. [Course in One Page](#course-in-one-page)
2. [Materials and How to Use Them](#materials-and-how-to-use-them)
3. [Grading and Workload Strategy](#grading-and-workload-strategy)
4. [Course Roadmap (Week-by-Week)](#course-roadmap-week-by-week)
5. [Project Finance (Video Notes)](#project-finance-video-notes)
6. [Week 2 Study Notes — Basic Financial Analysis](#week-2-study-notes--basic-financial-analysis)
7. [Exam Priorities (Based on Course Flow)](#exam-priorities-based-on-course-flow)
8. [Weekly Template (Reusable)](#weekly-template-reusable)

---

## Course in One Page

**Core skill:** translate real-world decisions into **cash flows + discount rates + risk-adjusted recommendations**.

By the end of the semester, you should be able to:
1) Convert a business/engineering decision into a **financial model**
2) Value it using **DCF/NPV** with an appropriate discount rate (eventually **WACC**)
3) Defend assumptions under **risk, uncertainty, default, and ethics constraints**

---

## Materials and How to Use Them

### Required
- **HBSP coursepack (OREM 8363 SP26)**
  All major cases live here (Eaton, Alibaba, WorldCom, AT&T, etc.).
  Buy early and skim cases ahead of time.

### Recommended (High ROI)
- **Financial Modeling (Benninga & Mofkadi)**
  Early chapters can feel abstract, but they build the math/Excel habits that make later weeks easier.
  Also: portions of the textbook and spreadsheet templates are posted on Canvas.

### Additional Reference
- **Finance for Engineers (Crundwell)**
  Helpful for foundations: evaluation, risk assessment, financial statements, and cash flow logic.

---

## Grading and Workload Strategy

### Points breakdown
- Intro post: **2**
- Weekly discussion questions: **24** (12 weeks x 2 questions)
- Test (individual, online): **15**
- Ethics paper (individual): **7**
- 2 group HWs (pairs, max 2 students): **14**
- 2 group projects (max 3 students): **28**
- Wrap-up paper (individual): **10**

**Strategy:** consistency on **weekly discussions + reusable templates** protects a large portion of your grade with predictable effort.

---

## Course Roadmap (Week-by-Week)

> This is the semester sequence + the main skill each block teaches.

### Week 1 — Intro / Setup
- Course expectations, tools, case method approach

### Week 2 — Math for finance (Benninga Ch. 1)
- PV, NPV, IRR, loan tables, FV, continuous compounding, XNPV/XIRR
- Abstract but foundational

### Week 3 — Eaton (major anchor case)
**Why it matters:**
- Comprehensive DCF overview
- Introduces CAPM-related concepts used to compute key parameters later
- Builds intuition for discounting and inputs like **WACC**

### Weeks 4–5 — Bonds + default risk + valuation + mergers
- **Alibaba:** issuing bonds, risk, pricing, timing, and bond fundamentals
- **WorldCom:** bond pricing + premium for default risk
- **AT&T/TimeWarner:** merger valuation + time value of money
- **Week 4:** Enron case + **Ethics paper due end of week 4**
- **Week 5:** Boeing case (connected to Eaton) + **Boeing HW due end of week 5**

> Tip: start Eaton early because Boeing builds on it.

### Week 6 — Hong Kong A & B
- Cost of capital, NPV decisions using financial information

### Week 7 — Ratios + capital structure + distress + bonds
- Anandam + Paramount: ratios + optimal capital structure (debt/equity tradeoff, distress risk)
- End of week 7: Cox (bonds) + **Cox HW due end of week 7**

### Week 8 — Corning + Iridium
- Financial ratios + financial structure decisions

### Week 9 — Canadian Pacific (advanced corporate finance blend)
- Acquisition + bidding process
- Capital structure + DCF + multiples
- Activist investors + fiduciary duties
- Option pricing + payoff diagrams

### Week 10 — Project finance begins in depth
- **Calpine:** project finance vs corporate finance
- **Petrolera:** why project finance, how to allocate project risk
- Project: **Molycorp** (capital structure + DCF + debt pricing + option pricing)

### Week 11 — Project finance benefits + modern techniques
- BP Amoco: benefits/structure
- PPL: modern techniques used by corporate financial managers

### Week 12 — Test window
- Test expected around week **11/12**
- Likely includes **WACC** and related valuation fundamentals

### Week 13 — Advanced topics + liquidity/cash management themes
- Syndicated lending themes
- Intel: distributing cash to holders; cost of holding cash
- Project: **Poland Motorway** (recap/capstone style)

### Week 14 — Advanced (risk beyond finance)
- Social enterprise + emerging market resources + political risk

### Week 15 — Wrap-up + buffer
- Final consolidation + finishing deliverables

---

## Project Finance (Video Notes)

### What project finance is
Used for **large, capital-intensive projects** (often infrastructure) where:
- a single party rarely funds the entire project
- financing is raised based on **project cash flows**

### Structure
- Create an **SPV (Special Purpose Vehicle)**
- **Ring-fenced** legal entity with **limited liability**
- Often **non-recourse** (or limited recourse):
  - lenders rely primarily on SPV/project cash flows and assets
  - rather than sponsor's broader balance sheet

### Roles and financing close
- **Sponsors** develop the project and negotiate key contracts until financing stage
- **Financial close** often targets a high leverage structure (e.g., ~30% equity / ~70% debt)

### Why do it?
- Enhances equity returns via leverage
- Smaller equity commitment
- Limits losses via ring-fencing
- Potential tax benefits (structure-dependent)
- Allocates risk through contracts (construction, ops, off-take, etc.)

### Difference from corporate finance
- Corporate finance: funding at holding/company level; broader collateral pool
- Project finance: funding isolated to SPV/project; lenders rely on project economics

> This becomes central around Weeks 10–11.

---

## Week 2 Study Notes — Basic Financial Analysis

Chapter goal: finance basics + how to implement them in Excel.

### 1) Present Value (PV)
**Idea:** what is a future cash flow worth today?

Single cash flow:
- `PV = CF / (1 + r)^t`

Excel:
- `PV(rate, nper, pmt, [fv], [type])`

---

### 2) Net Present Value (NPV)
**Idea:** value today of all cash flows minus the cost today.

Conceptually:
- `NPV = Σ CF_t / (1 + r)^t`

#### Excel trap: Excel's `NPV()` is misnamed
Excel:
- `NPV(rate, CF1:CFN)` discounts starting at **t = 1**

Correct pattern (when CF0 exists):
- `NPV_total = CF0 + NPV(rate, CF1:CFN)`

This is one of the most common modeling mistakes and shows up in exams.

---

### 3) Annuities, perpetuities, and growth
Covered concepts:
- PV of annuity
- PV of perpetuity
- growing annuity
- growing perpetuity
- Gordon formula (growing perpetuity logic)

Reminder:
- Perpetuity = infinite annuity
- Growing perpetuity = foundational shortcut for many valuation assumptions

---

### 4) IRR (Internal Rate of Return)
**Idea:** discount rate that makes NPV = 0.

Excel:
- `IRR(values, [guess])`

#### Critical warning: Multiple IRRs
If cash flows change sign more than once (e.g., `- + - +`), there may be:
- multiple IRRs
- or no meaningful IRR

---

### 5) Flat payment schedules + loan tables
Used for debt schedules / mortgages:
- fixed payment each period
- interest portion decreases over time
- principal portion increases over time

Excel:
- `PMT(rate, nper, pv, [fv], [type])`

---

### 6) Future Value (FV) + accumulation
Future value = what money becomes after compounding.

Excel:
- `FV(rate, nper, pmt, [pv], [type])`

Also includes a pension-style structure:
- contribute for a period, then withdraw later

---

### 7) Continuous compounding + continuous discounting
Covered concepts:
- continuous compounding
- continuous discounting
- continuously compounded returns

Key idea:
- continuous compounding uses exponential growth/decay rather than discrete periods

---

### 8) Time-dated cash flows (XNPV / XIRR)
For irregular dates (real life):
- `XNPV(rate, values, dates)`
- `XIRR(values, dates, [guess])`

Use when cash flows do NOT occur at equal intervals.

---

## Exam Priorities (Based on Course Flow)

Test is expected around Week 11/12 and includes topics like **WACC**.

To be ready, master this chain:
1) PV / NPV / IRR mechanics (Week 2)
2) DCF modeling discipline (Eaton + Boeing)
3) Cost of capital logic (CAPM inputs appear early and recur)
4) Debt pricing + default premium intuition (Alibaba / WorldCom / Cox)
5) Capital structure tradeoffs and distress logic (Paramount, ratios block)

---

## Weekly Template (Reusable)

### A) 1-page Concept Sheet
- Key formulas
- Excel functions
- 3 most common mistakes
- 3 "explain it in words" bullets

### B) 1-page Case Sheet
- Decision being made
- Model structure (inputs → cash flows → discount rate → value)
- Top 5 assumptions
- Top 3 sensitivities + what would change the recommendation

### C) Discussion Prep (fast but strong)
For each discussion question:
- 1 quantitative insight (driver/formula/sensitivity)
- 1 judgment insight (risk, incentives, realism, ethics)
