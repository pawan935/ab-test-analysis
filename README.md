# 🧪 A/B Test Analysis: Does the New Checkout Increase Sales?

An e-commerce company tested a **new 1-page checkout (B)** against its **old 3-step checkout (A)** on 64,000 visitors for 3 weeks.
**The question:** should we roll it out to everyone?

This project covers the full statistical workflow a product or growth team expects, from checking the experiment was valid to a clear go/no-go recommendation.

**Skills:** hypothesis testing · confidence intervals · power analysis · multiple-testing correction · Bayesian A/B testing · bootstrap · Python (pandas, SciPy, statsmodels)

> Data is **synthetic** with known ground truth ([`generate_data.py`](generate_data.py)), so the analysis can be checked: did it recover the effect that was built in?

---

## 📌 Result

| | Control (A) | Treatment (B) |
|---|---|---|
| Conversion rate | 4.25% | **4.61%** |
| Relative lift | — | **+8.5%** (p = 0.026) |
| 95% CI of difference | — | +0.04 to +0.68 points |
| P(B > A), Bayesian | — | **98.7%** |

![Conversion with confidence intervals](charts/01_conversion_ci.png)

**Decision: ship the new checkout, starting with mobile.**
- The lift comes almost entirely from **mobile** (+13%, significant after Holm correction). Desktop shows no change.
- Average order value is unchanged, so the gain comes from **more buyers, not bigger baskets**.
- The revenue-per-user gain is **not yet statistically significant**, and the test was somewhat under-powered (60%), so post-launch monitoring is part of the recommendation.

![Effect by device](charts/03_segment_effects.png)

---

## 🔍 What the analysis checks

| Step | Method | Why it matters |
|---|---|---|
| 1. Sample ratio mismatch | Chi-square test on group sizes | A broken 50/50 split invalidates the whole test |
| 2. Segment balance | Chi-square on device/country/visitor type | Confirms randomisation worked |
| 3. Primary metric | Two-proportion z-test + 95% CI | Is the conversion lift real? |
| 4. Revenue per user | Welch t-test + bootstrap CI | Revenue is skewed, so the bootstrap is more reliable |
| 5. Average order value | Mann-Whitney U | Did B change basket size? |
| 6. Power analysis | statsmodels `NormalIndPower` | Was the sample big enough? What sample size is needed next time? |
| 7. Segments | Per-device z-tests + **Holm correction** | Avoids false positives from testing many segments |
| 8. Novelty effect | Daily and cumulative lift | Is the lift just curiosity in the first days? |
| 9. Bayesian | Beta-Binomial posteriors, P(B>A), expected loss | Easier for business stakeholders to read than p-values |

![Lift over time](charts/02_lift_over_time.png)

📄 **Full write-up:** [REPORT.md](REPORT.md)

---

## ▶️ Run it
```bash
pip install -r requirements.txt
python generate_data.py   # creates data/experiment_users.csv
python analysis.py        # creates charts/ and REPORT.md
```

## 📁 Structure
```
├── generate_data.py      # synthetic experiment with known effects
├── analysis.py           # full statistical analysis
├── data/experiment_users.csv
├── charts/               # 4 charts used in the report
└── REPORT.md             # decision-ready write-up
```

---
**Pawan Kumar** · Data Analyst · [Portfolio website](https://pawan-data-analyst.netlify.app/) · [LinkedIn](https://www.linkedin.com/in/pawankumar-data-analyst/) · [All projects](https://github.com/pawan935)
