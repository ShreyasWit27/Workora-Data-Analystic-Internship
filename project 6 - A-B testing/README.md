# Zephyrlink Fibre — Checkout A/B Testing & Hypothesis Testing

**Workora Data Analytics Internship — Task 6 of 7**  
**Author:** Shreyash Gunpal Desai | **Recipient:** Workora Internship Evaluation Team | **Date:** 21 December 2026  

---

## 1. Project Overview
This project evaluates a 21-day online controlled experiment (**6–26 October 2026**) conducted for **Zephyrlink Fibre**, a fictional Indian home broadband provider operating across 40+ cities. Across **34,995 website visitors**, the product team tested a redesigned **one-page checkout displaying UPI first (Variant B)** against the existing **three-step checkout (Control A)** to determine whether simplifying payment reduces checkout friction and increases broadband plan orders without hurting revenue per visitor.

**Executive Verdict:** **Launch Variant B (one-page UPI-first checkout)** via a staged rollout with a 5%–10% post-launch holdback monitor. Variant B delivered a statistically significant **+1.13 percentage-point conversion lift** (`10.85%` -> `11.98%`, `+10.40%` relative lift, $p = 0.000907$) and raised Revenue per Visitor (RPV) by **+₹14.70/visitor** (`+8.32%`, $p = 0.0119$).

---

## 2. Problem Statement
Zephyrlink Fibre's legacy checkout required visitors to complete three sequential steps (*Plan & Address -> Installation Slot -> Payment*). High mobile traffic (`62.9%` of visitors) and widespread UPI adoption in India motivated testing a single-page checkout highlighting UPI upfront.

The objective of this analysis is to answer three core business questions with statistical rigour:
1. Does Variant B produce a statistically significant and practically meaningful lift in **conversion rate** ($\alpha = 0.05$, two-sided)?
2. Does Variant B preserve or improve **Revenue per Visitor (RPV)** as a business guardrail?
3. Should Zephyrlink Fibre **launch Variant B**, **keep Control A**, or **continue running the experiment**?

---

## 3. Dataset Description
The raw experiment log ([`zephyrlink_checkout_ab_test.csv`](zephyrlink_checkout_ab_test.csv)) contains **34,995 rows × 8 columns** (one row per unique website visitor), with **0 missing values**, **0 duplicate rows**, and **0 duplicate `VisitorID`s**.

| Column | Type | Description | Observed Values / Summary |
|---|---|---|---|
| `VisitorID` | `str` | Unique visitor identifier | `V000001` – `V034995` (34,995 unique) |
| `VisitDate` | `date` | Calendar date of visit | `2026-10-06` to `2026-10-26` (21 consecutive days) |
| `Variant` | `str` | Experimental group assignment | `A` (Control): 17,534 (50.10%) · `B` (Variant): 17,461 (49.90%) |
| `Device` | `str` | Visitor device category | `Mobile` (62.86%) · `Desktop` (32.28%) · `Tablet` (4.86%) |
| `TrafficSource` | `str` | Acquisition channel | `Organic` (36.07%) · `Ads` (29.84%) · `Social` (17.86%) · `Direct` (16.23%) |
| `VisitorType` | `str` | Visitor history | `New` (71.99%) · `Returning` (28.01%) |
| `Converted` | `str` | Primary conversion outcome | `No` (31,002; 88.59%) · `Yes` (3,993; 11.41%) |
| `OrderValueINR` | `int64` | First-payment order value (₹) | `0` if non-converted; 5 plan tiers (`₹999`, `₹1,199`, `₹1,499`, `₹1,799`, `₹2,599`) if converted |

---

## 4. Technologies Used
- **Python 3.14** (`.venv`)
- **Data Manipulation & Validation:** `pandas`, `numpy`
- **Statistical Testing & Power Analysis:** `scipy` (`scipy.stats`), `statsmodels` (`proportions_ztest`, `confint_proportions_2indep`, `proportion_effectsize`, `NormalIndPower`, `multipletests`, `formula.api`)
- **Data Visualisation:** `matplotlib`, `seaborn`
- **Reporting & Deliverables:** `jupyter`, `nbconvert`, `nbformat`, `python-docx`, `reportlab`, `pillow`

---

## 5. A/B Testing Methodology
The end-to-end workflow in [`AB_Testing_Analysis.ipynb`](AB_Testing_Analysis.ipynb) follows 11 structured stages:
1. **Data Understanding & Cleaning:** Schema verification, whitespace/domain validation, duplicate/missing audits, date continuity check, and conversion–revenue 1:1 consistency validation.
2. **Hypothesis Formulation:** Two-sided test at $\alpha = 0.05$ ($H_0: p_B = p_A$, $H_1: p_B \neq p_A$), with RPV as guardrail.
3. **Sample Ratio Mismatch (SRM) Check:** Chi-Square goodness-of-fit test on the 50:50 split ($\alpha_{\text{SRM}} = 0.001$), daily balance check, and segment allocation independence tests.
4. **Conversion Rate & Revenue Metrics:** Visitor counts, order counts, conversion rates, absolute lift (pp), relative lift (%), RPV, and AOV.
5. **Two-Sample Proportion Z-Test:** Pooled standard error calculation, cross-checked against `statsmodels.stats.proportion.proportions_ztest`.
6. **Chi-Square Test of Independence:** $2 \times 2$ contingency table without continuity correction (`correction=False`), verifying $\chi^2 = z^2$.
7. **P-Value & 95% Confidence Interval:** Unpooled Wald 95% CI cross-checked with the Newcombe score interval.
8. **Cohen's $h$ Effect Size & Practical Significance:** Arcsine transformation effect size paired with monthly incremental order and revenue projections.
9. **Sample Size & Statistical Power:** Required sample size per group at baseline $p_A = 10.85\%$ ($\alpha = 0.05$, power $= 80\%$) for MDEs of `1.0 pp`, `1.5 pp`, and `2.0 pp`, plus achieved power at the observed lift.
10. **Segment, Guardrail & Novelty Checks:** Stratified tests across `Device`, `TrafficSource`, and `VisitorType` with Holm-Bonferroni correction; Welch's $t$ / Mann-Whitney $U$ guardrail tests on RPV and AOV; and daily/weekly novelty diagnostics (`Days 1–3` vs `Days 4–21`, `Weeks 1–3`, and logistic interaction tests).
11. **Executive Business Recommendation:** Decision matrix evaluation, rollout strategy, and explicit scope limitations.

---

## 6. Statistical Results

### Overall Experiment Performance
| Group | Visitors | Orders | Conversion Rate | Total Revenue (₹) | Revenue per Visitor (₹) | Average Order Value (₹) |
|---|---:|---:|---:|---:|---:|---:|
| **Control A (3-Step Checkout)** | 17,534 | 1,902 | **10.85%** | ₹3,098,098 | ₹176.69 | ₹1,628.86 |
| **Variant B (One-Page UPI)** | 17,461 | 2,091 | **11.98%** | ₹3,341,809 | ₹191.39 | ₹1,598.19 |
| **Difference / Lift (B − A)** | -73 | +189 | **+1.13 pp (+10.40%)** | +₹243,711 | **+₹14.70 (+8.32%)** | -₹30.68 (-1.88%) |

### Inference, Effect Size & Power Summary
| Metric | Value | Interpretation |
|---|---|---|
| **SRM Chi-Square Check** | $\chi^2 = 0.1523,\; p = 0.6964$ | Balanced 50:50 split ($p \ge 0.001$) |
| **Two-Sample Proportion Z-Test** | $z = 3.3178,\; p = 0.000907$ | Statistically significant ($p < 0.05 \Rightarrow$ Reject $H_0$) |
| **2×2 Chi-Square Test (`correction=False`)** | $\chi^2 = 11.0079,\; p = 0.000907$ | Identical to $z^2$; confirms Z-test |
| **95% Confidence Interval (Wald & Newcombe)** | **`[+0.46, +1.79]` pp** | Entire interval strictly above zero |
| **Cohen's $h$ Effect Size** | **`0.0355`** | +1.13 extra orders per 100 visitors (~564 orders/month at ~50k monthly visits) |
| **Required Sample Size (1.0 pp MDE, 80% power)** | `15,791` per group (`31,582` total) | Exceeded by actual test (`17,534` / `17,461`); **91.3% achieved power** at observed lift |
| **RPV Guardrail (Welch / Mann-Whitney)** | `+₹14.70` ($p = 0.0119$ / $p = 0.0013$) | Guardrail passed with significant RPV gain |
| **Novelty Stability (`Days 4–21` / `Week 3`)** | `+0.99 pp` ($p = 0.0072$) / `+0.39 pp` ($p = 0.5070$) | Post-Day-3 lift remains significant; Week 3 softened (interaction $p = 0.134$, non-significant) |

### Segment Highlights
- **Device:** `Mobile` (`n = 21,999`, 62.9% of traffic) drove the largest device lift at **+1.31 pp** ($p = 0.0018$, $p_{\text{Holm}} = 0.0164$). `Desktop` trended positively (**+1.02 pp**, $p = 0.1029$); `Tablet` (`n = 1,700`) was flat (**-0.26 pp**, $p = 0.8580$).
- **Traffic Source:** Paid `Ads` gained **+2.02 pp** ($p = 0.0023$, $p_{\text{Holm}} = 0.0185$), while `Direct` (+1.05 pp), `Social` (+0.86 pp), and `Organic` (+0.62 pp) also trended upward.
- **Visitor Type:** `New` visitors gained **+1.17 pp** ($p = 0.0024$, $p_{\text{Holm}} = 0.0185$); `Returning` visitors gained **+1.02 pp** ($p = 0.1442$).

---

## 7. Visualisations
All charts are exported at 300 DPI inside [`charts/`](charts/):

| Chart | Description | Preview |
|---|---|---|
| **Conversion Rate & RPV Guardrail** | Control A vs. Variant B conversion and RPV with 95% CIs | ![Conversion Rate Comparison](charts/01_conversion_rate_comparison.png) |
| **Visitor Distribution & SRM** | Overall 50:50 split and daily traffic stability | ![Visitor Distribution](charts/02_visitor_distribution.png) |
| **Device Conversion** | Mobile, Desktop, and Tablet conversion rates | ![Device Conversion](charts/03_device_conversion.png) |
| **Traffic Source Conversion** | Ads, Organic, Social, and Direct conversion performance | ![Traffic Source Conversion](charts/04_traffic_source_conversion.png) |
| **Visitor Type Conversion** | New vs. Returning visitor conversion rates | ![Visitor Type Conversion](charts/05_visitor_type_conversion.png) |
| **Novelty Effect & Weekly Trend** | 21-day daily lift and Weeks 1–3 confidence intervals | ![Novelty Effect Trend](charts/06_novelty_effect_trend.png) |
| **Hypothesis Test & Power Curve** | $H_0$ sampling distribution ($z = 3.32$) & MDE sample size curve | ![Hypothesis Test & Power](charts/07_hypothesis_test_and_power.png) |

---

## 8. Final Business Recommendation
- **Launch Variant B (New One-Page UPI-First Checkout):** All statistical and guardrail criteria are satisfied ($p = 0.000907 < 0.05$, 95% CI `[+0.46, +1.79]` pp strictly above zero, RPV `+₹14.70/visitor`, SRM passed, and `91.3%` achieved power). At ~50,000 monthly visits, launching Variant B represents roughly **+564 incremental broadband orders/month** (~₹7.35 lakh/month in first-payment order value).
- **Rollout & Risk Mitigation:** Deploy Variant B to **90%–95% of traffic** while maintaining a **5%–10% holdback monitor for 2–4 weeks** to confirm Week 3's softer lift (`+0.39 pp`) does not represent delayed novelty decay, track AOV/plan-tier mix (`-1.88%`, $p = 0.0845$), and run responsive QA on Tablet viewports.
- **Limitations:** Findings reflect a three-week October 2026 window (seasonality may vary), exclude orders placed after 26 October 2026, and use simulated Workora practice data.

---

## 9. Repository Structure & Reproduction
```text
project 6 - A-B testing/
├── charts/
│   ├── 01_conversion_rate_comparison.png
│   ├── 02_visitor_distribution.png
│   ├── 03_device_conversion.png
│   ├── 04_traffic_source_conversion.png
│   ├── 05_visitor_type_conversion.png
│   ├── 06_novelty_effect_trend.png
│   └── 07_hypothesis_test_and_power.png
├── AB_Testing_Analysis.ipynb       # Complete executable Python A/B testing notebook
├── AB_Testing_Report.pdf           # Formatted 5-page executive & technical report
├── Decision_Memo.docx              # Stakeholder decision memo
├── README.md                       # Project documentation
├── requirements.txt                # Python dependencies
├── .gitignore                      # Excludes local venvs, caches & reference templates
└── zephyrlink_checkout_ab_test.csv # Original visitor-level experiment dataset (34,995 rows)
```

### Run Locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate  |  macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook AB_Testing_Analysis.ipynb
```
