"""
Generate a realistic SYNTHETIC A/B test dataset: an e-commerce checkout-page experiment.

Scenario: the control (A) uses the old 3-step checkout; the treatment (B) is a new 1-page checkout.
Ground truth built into the data (the analysis has to discover it):
  - B lifts conversion on MOBILE, has ~no effect on desktop
  - average order value is unchanged
  - a short novelty spike in the first 2 days of B

Output: data/experiment_users.csv  (one row per user in the experiment)
"""
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(11)
OUT = Path(__file__).parent / "data"
OUT.mkdir(exist_ok=True)

N = 64_000
days = pd.date_range("2024-03-04", periods=21, freq="D")  # 3 full weeks

users = pd.DataFrame({
    "user_id": [f"U{100000 + i}" for i in range(N)],
    "assigned_at": rng.choice(days, N) + pd.to_timedelta(rng.integers(0, 86_400, N), unit="s"),
    "group": rng.choice(["control", "treatment"], N, p=[0.5, 0.5]),
    "device": rng.choice(["mobile", "desktop", "tablet"], N, p=[0.58, 0.35, 0.07]),
    "country": rng.choice(["US", "UK", "IN", "Other"], N, p=[0.45, 0.25, 0.15, 0.15]),
    "visitor_type": rng.choice(["new", "returning"], N, p=[0.62, 0.38]),
})

# baseline conversion probability by segment
base = (0.030
        + np.where(users["device"] == "desktop", 0.012, 0)
        + np.where(users["device"] == "tablet", 0.004, 0)
        + np.where(users["visitor_type"] == "returning", 0.014, 0)
        + np.where(users["country"].isin(["US", "UK"]), 0.004, 0))

# treatment effect: strong on mobile, small on tablet, none on desktop
lift = np.select([users["device"] == "mobile", users["device"] == "tablet"], [0.16, 0.05], 0.0)
is_t = users["group"] == "treatment"
day_idx = (users["assigned_at"].dt.normalize() - days[0]).dt.days
novelty = np.where(is_t & (day_idx < 2), 0.20, 0.0)  # extra curiosity clicks early on
p = base * (1 + np.where(is_t, lift, 0) + novelty)

users["converted"] = rng.random(N) < p
aov = rng.lognormal(mean=np.log(62), sigma=0.55, size=N)  # same AOV distribution for both groups
users["revenue"] = np.where(users["converted"], aov.round(2), 0.0)
users["assigned_at"] = users["assigned_at"].dt.strftime("%Y-%m-%d %H:%M:%S")

users.to_csv(OUT / "experiment_users.csv", index=False)
print(f"wrote {len(users):,} users | conversions: {users['converted'].sum():,}")
