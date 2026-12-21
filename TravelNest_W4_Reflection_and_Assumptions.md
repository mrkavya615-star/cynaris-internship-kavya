# TravelNest OTA — One-Page Engagement Reflection & Assumptions (Week 4)

## 1. Key Analytical Assumptions Made
1. **Cohort Definition:** Customers were assigned to monthly cohorts based on their **first completed booking month (`cohort_index = 0`)** rather than account registration date, ensuring retention reflects active revenue behaviour.
2. **Gross Booking Revenue Basis:** Lifetime Value (LTV) was computed as cumulative completed booking revenue (`booking_revenue`) per unique `customer_id`, excluding cancelled or refunded orders.
3. **Channel Attribution & CAC:** First-touch acquisition channel attribution was used, paired with benchmark channel Customer Acquisition Costs (`₹950` Organic SEO, `₹1,800` Corporate Direct, `₹2,400` OTA Meta-Search, `₹3,100` Paid Social).
4. **Statistical Testing Assumption:** Because cohort sizes and variances differ slightly across months, **Welch's unequal-variance two-sample t-test** (`p < 0.001`) and 95% confidence intervals were used instead of assuming equal variance.

## 2. What I Would Do With More Time
1. **Net Margin LTV (Contribution Margin):** Incorporate hotel commission take-rates, payment gateway fees, and promotional discount codes to compute net profit LTV rather than gross revenue LTV.
2. **Predictive Churn Scoring & Cox Survival Modelling:** Train a survival/hazard model using lead time, room tier, and days-since-last-stay to trigger automated win-back offers at Day 75 before the 3-month drop-off.
3. **Multi-Touch Attribution:** Compare first-touch vs. linear multi-touch attribution for corporate travelers who discover TravelNest via Meta-Search before signing Corporate Direct contracts.

## 3. What I Learned During the TravelNest OTA Engagement
1. **End-to-End Analytics Lifecycle:** Translated raw B2B hotel order tables through schema auditing, null/outlier cleaning, KPI exploration, cohort retention heatmaps, and hypothesis testing into board-ready strategic recommendations.
2. **Statistical Rigor Over Raw Averages:** Learned why comparing cohort averages without 95% confidence intervals and Welch's t-tests can mislead stakeholders when seasonal sample sizes vary.
3. **Executive Storytelling:** Learned how to pair technical artifacts (Python scripts, CSV matrices, statistical p-values) with clear LTV:CAC business actions that a Head of Business can act on immediately.
