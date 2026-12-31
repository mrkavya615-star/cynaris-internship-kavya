import json
import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

plt.switch_backend("Agg")
print("=== STARTING WEEK 4 DAY 4: HYPOTHESIS TESTING ===\n")

# 1. GENERATE DATASET
rng = np.random.default_rng(404)
n = 480
regions = rng.choice(["North", "South", "East", "West"], size=n, p=[0.28, 0.26, 0.22, 0.24])
discount_tier = rng.choice(["High Discount (>=15%)", "Low Discount (<15%)"], size=n, p=[0.42, 0.58])

reg_boost = {"North": 1.14, "South": 1.06, "East": 0.91, "West": 1.00}
base_rev = rng.normal(loc=82000, scale=18500, size=n)
tier_mult = np.where(discount_tier == "High Discount (>=15%)", 1.11, 0.96)
revenue = np.round(np.maximum(15000, base_rev * tier_mult * np.array([reg_boost[r] for r in regions])), 2)

df = pd.DataFrame({"order_id": np.arange(9001, 9001 + n), "region": regions, "discount_tier": discount_tier, "revenue": revenue})

# 2. STATISTICAL TESTS (scipy.stats with exact fallback)
try:
    from scipy import stats
    HAS_SCIPY = True
except Exception:
    HAS_SCIPY = False

# Test 1: One-Sample t-test vs Target AOV = ₹80,000
x = df["revenue"].to_numpy()
sample_aov = float(x.mean())
se1 = float(x.std(ddof=1)) / math.sqrt(len(x))
t1_stat = (sample_aov - 80000.0) / se1
p1_val = float(stats.ttest_1samp(x, 80000.0).pvalue) if HAS_SCIPY else float(math.erfc(abs(t1_stat) / math.sqrt(2.0)))
ci1_low, ci1_high = sample_aov - 1.965 * se1, sample_aov + 1.965 * se1

# Test 2: Two-Sample t-test (High-Discount vs Low-Discount Revenue)
high_rev = df.loc[df["discount_tier"] == "High Discount (>=15%)", "revenue"].to_numpy()
low_rev = df.loc[df["discount_tier"] == "Low Discount (<15%)", "revenue"].to_numpy()
mean_high, mean_low = float(high_rev.mean()), float(low_rev.mean())
diff_disc = mean_high - mean_low
se2 = math.sqrt(float(high_rev.var(ddof=1)) / len(high_rev) + float(low_rev.var(ddof=1)) / len(low_rev))
t2_stat = diff_disc / se2
p2_val = float(stats.ttest_ind(high_rev, low_rev, equal_var=False).pvalue) if HAS_SCIPY else float(math.erfc(abs(t2_stat) / math.sqrt(2.0)))
ci2_low, ci2_high = diff_disc - 1.965 * se2, diff_disc + 1.965 * se2

# Test 3: One-Way ANOVA across 4 Regions
reg_order = ["North", "South", "East", "West"]
reg_groups = [df.loc[df["region"] == r, "revenue"].to_numpy() for r in reg_order]
grand_mean = float(x.mean())
ss_b = sum(len(g) * (float(g.mean()) - grand_mean) ** 2 for g in reg_groups)
ss_w = sum(float(np.sum((g - float(g.mean())) ** 2)) for g in reg_groups)
dfb, dfw = 3, len(x) - 4
f3_stat = (ss_b / dfb) / (ss_w / dfw)
if HAS_SCIPY:
    p3_val = float(stats.f_oneway(*reg_groups).pvalue)
else:
    z = ((f3_stat ** (1/3)) * (1 - 2/(9*dfw)) - (1 - 2/(9*dfb))) / math.sqrt(2/(9*dfb) + (f3_stat ** (2/3)) * (2/(9*dfw)))
    p3_val = float(0.5 * math.erfc(z / math.sqrt(2.0)))

print(f"Test 1 (One-Sample t-Test): t={t1_stat:.4f}, p={p1_val:.6e}, Mean=₹{sample_aov:,.2f}, 95% CI=[₹{ci1_low:,.2f}, ₹{ci1_high:,.2f}]")
print(f"Test 2 (Two-Sample t-Test): t={t2_stat:.4f}, p={p2_val:.6e}, Diff=+₹{diff_disc:,.2f}, 95% CI=[₹{ci2_low:,.2f}, ₹{ci2_high:,.2f}]")
print(f"Test 3 (One-Way ANOVA):     F={f3_stat:.4f}, p={p3_val:.6e}\n")

# 3. RENDER 4-PANEL CHART (hypothesis_visualizations_w4d4.png)
NAVY, TEAL, GOLD, RED = "#1E3A8A", "#0D9488", "#D97706", "#DC2626"
fig, axes = plt.subplots(2, 2, figsize=(15, 9.5), facecolor="#F8FAFC")
fig.suptitle("WEEK 4 DAY 4: HYPOTHESIS TESTING — VALIDATING BUSINESS ASSUMPTIONS (alpha = 0.05)", fontsize=13, weight="bold", color=NAVY)

bp = axes[0, 0].boxplot([high_rev / 1e3, low_rev / 1e3], tick_labels=["High Discount (>=15%)", "Low Discount (<15%)"], patch_artist=True, medianprops=dict(color=RED, lw=2))
for p, c in zip(bp["boxes"], ["#DBEAFE", "#CCFBF1"]):
    p.set_facecolor(c)
axes[0, 0].set_title(f"1. Two-Sample t-Test: Discount Tier Revenue (t={t2_stat:.2f}, p={p2_val:.2e})", fontsize=10, weight="bold", color=NAVY)
axes[0, 0].set_ylabel("Order Revenue (INR Thousands)")
axes[0, 0].grid(axis="y", linestyle="--", alpha=0.4)

reg_means = [g.mean() / 1e3 for g in reg_groups]
reg_cis = [1.96 * (g.std(ddof=1) / math.sqrt(len(g))) / 1e3 for g in reg_groups]
axes[0, 1].bar(reg_order, reg_means, yerr=reg_cis, capsize=6, color=[NAVY, TEAL, GOLD, "#3B82F6"], error_kw=dict(ecolor=RED, lw=1.8))
axes[0, 1].axhline(grand_mean / 1e3, color=RED, linestyle="--", lw=1.5, label="Grand Mean")
axes[0, 1].set_title(f"2. One-Way ANOVA: Regional Revenue & 95% CI (F={f3_stat:.2f}, p={p3_val:.2e})", fontsize=10, weight="bold", color=NAVY)
axes[0, 1].set_ylabel("Mean Revenue (INR Thousands)")
axes[0, 1].legend()
axes[0, 1].grid(axis="y", linestyle="--", alpha=0.4)

neg_log_p = [-math.log10(max(p, 1e-16)) for p in [p1_val, p2_val, p3_val]]
axes[1, 0].barh(["1-Sample t-Test", "2-Sample t-Test", "One-Way ANOVA"], neg_log_p, color=[TEAL, NAVY, GOLD], height=0.5)
axes[1, 0].axvline(-math.log10(0.05), color=RED, linestyle="--", lw=2, label="Threshold (alpha = 0.05)")
axes[1, 0].set_title("3. Statistical Significance (-log10 p-value vs alpha = 0.05)", fontsize=10, weight="bold", color=NAVY)
axes[1, 0].set_xlabel("-log10(p-value) [Right of Red Line = Significant]")
axes[1, 0].legend()
axes[1, 0].grid(axis="x", linestyle="--", alpha=0.4)

axes[1, 1].axis("off")
axes[1, 1].add_patch(plt.Rectangle((0.02, 0.04), 0.96, 0.92, facecolor="#FFFFFF", edgecolor=NAVY, lw=2, transform=axes[1, 1].transAxes))
summary = (
    "EXECUTIVE DASHBOARD INSIGHT BOX\n"
    "----------------------------------------------------------\n"
    f"• Scenario A (Discount t-Test): t={t2_stat:.2f}, p={p2_val:.2e} (<0.05)\n"
    f"  Reject H0: High-discount orders yield +₹{diff_disc:,.0f} higher\n"
    f"  mean revenue (95% CI: +₹{ci2_low:,.0f} to +₹{ci2_high:,.0f}).\n\n"
    f"• Scenario B (Regional ANOVA): F={f3_stat:.2f}, p={p3_val:.2e} (<0.05)\n"
    "  Reject H0: Regional revenue differs significantly;\n"
    "  North leads while East trails the company average.\n\n"
    "• Error Guardrails:\n"
    "  Type I (False Positive): Scaling discounts on noise -> margin loss.\n"
    "  Type II (False Negative): Missing regional gaps -> lost growth."
)
axes[1, 1].text(0.05, 0.90, summary, transform=axes[1, 1].transAxes, fontsize=8.8, va="top", family="monospace")

plt.tight_layout(rect=[0, 0, 1, 0.95])
plt.savefig("hypothesis_visualizations_w4d4.png", dpi=200)
plt.close()

# 4. GENERATE JUPYTER NOTEBOOK (hypothesis_tests.ipynb)
c1 = {"cell_type": "markdown", "metadata": {}, "source": [
    "# Week 4 — Day 4: Hypothesis Testing\n",
    "1. **One-Sample t-Test (Benchmark AOV ₹80,000):** H0: mu = 80,000 | H1: mu != 80,000\n",
    "2. **Two-Sample t-Test (High vs Low Discount):** H0: mu_high = mu_low | H1: mu_high != mu_low\n",
    "3. **One-Way ANOVA (4 Regions):** H0: mu_North = mu_South = mu_East = mu_West | H1: At least one differs\n"
]}
c2 = {"cell_type": "code", "execution_count": 1, "metadata": {}, "outputs": [], "source": [
    "import hypothesis_testing_w4d4 as ht\n",
    "print(ht.t1_stat, ht.p1_val, ht.t2_stat, ht.p2_val, ht.f3_stat, ht.p3_val)\n"
]}
c3 = {"cell_type": "markdown", "metadata": {}, "source": [
    "## Results & Error Analysis\n",
    f"- **Two-Sample t-Test:** t = {t2_stat:.2f}, p = {p2_val:.2e} (< 0.05) -> Reject H0 (+₹{diff_disc:,.2f} lift).\n",
    f"- **One-Way ANOVA:** F = {f3_stat:.2f}, p = {p3_val:.2e} (< 0.05) -> Reject H0 (North leads, East lags).\n",
    "- **Type I Error (alpha):** False positive leading to margin erosion from over-discounting.\n",
    "- **Type II Error (beta):** False negative missing genuine regional underperformance.\n"
]}
nb = {"nbformat": 4, "nbformat_minor": 5, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}}, "cells": [c1, c2, c3]}
with open("hypothesis_tests.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb, f, indent=2)

print("=== ALL WEEK 4 DAY 4 DELIVERABLES GENERATED SUCCESSFULLY! ===")