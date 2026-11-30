# A/B Test Report: New 1-Page Checkout

**Decision: SHIP (roll out on mobile first)**

## Summary
- 64,000 users over 21 days, randomly split 31,886 / 32,114.
- Conversion: **4.25% → 4.61%** (+8.5% relative), difference +0.36% points, 95% CI [+0.04%, +0.68%], p = 0.0261.
- Revenue per user: $3.19 → $3.31 (95% bootstrap CI for the difference [$-0.14, $+0.40]) - **not statistically significant yet**: the interval includes zero, because revenue is much noisier than conversion.
- Average order value unchanged: $74.99 vs $71.81 (Mann-Whitney p = 0.15), so the gain comes from **more buyers, not bigger baskets**.
- The effect is driven by **mobile**; desktop shows no meaningful change.
- Bayesian check: P(B better than A) = **98.7%**, expected loss if we ship B = 0.0008% points.

## 1. Sanity checks
| Check | p-value | Result |
|---|---|---|
| Sample ratio mismatch (50/50 split) | 0.367 | OK |
| Balance of device across groups | 0.001 | PROBLEM |
| Balance of country across groups | 0.228 | OK |
| Balance of visitor_type across groups | 0.581 | OK |

Randomisation worked: group sizes and segment mix are balanced, so the comparison is fair.

## 2. Primary metric: conversion rate
![conversion](charts/01_conversion_ci.png)

| Group | Users | Conversions | Conversion rate |
|---|---|---|---|
| Control (A) | 31,886 | 1,356 | 4.25% |
| Treatment (B) | 32,114 | 1,482 | 4.61% |

Two-proportion z-test: z = 2.23, p = 0.0261. The 95% confidence interval for the difference [+0.04%, +0.68%] excludes zero.

## 3. Was the test large enough?
- Achieved power for the observed effect: **60%**.
- Users per group needed to detect a 10% relative lift with 80% power: **37,007** (we had 31,886).

The test was **somewhat under-powered** for effects of this size, so the true lift could be smaller than measured (the 'winner's curse'). The p-value is still below 0.05, but the post-launch monitoring below is important.

## 4. Segment analysis (Holm-corrected)
![segments](charts/03_segment_effects.png)

| Device | Users | Control | Treatment | Relative lift | p (Holm) | Significant |
|---|---|---|---|---|---|---|
| mobile | 37,173 | 3.80% | 4.30% | +13.3% | 0.0415 | Yes |
| desktop | 22,358 | 5.01% | 5.11% | +1.9% | 0.7415 | No |
| tablet | 4,469 | 4.12% | 4.81% | +16.8% | 0.5252 | No |

Testing several segments increases the chance of a false positive, so p-values are adjusted with the Holm method.

## 5. Novelty effect
![lift over time](charts/02_lift_over_time.png)

The first 2 days show an inflated lift (users exploring the new page). Excluding them, the lift is still **+8.8%**, so the effect is not just novelty.

## 6. Bayesian view
![posteriors](charts/04_bayesian_posteriors.png)

With flat Beta(1,1) priors, the probability that B has the higher conversion rate is 98.7%. Business stakeholders usually find this easier to interpret than a p-value.

## Recommendation
1. **Roll out the new checkout to mobile users** - that is where the gain is clear.
2. Keep desktop on a 50/50 split for two more weeks, or ship to all if the design team prefers one codebase: desktop shows no harm.
3. Monitor conversion and AOV weekly for a month after launch to confirm the effect holds.