# Hypothesis Testing Example (Conversion Rates Before vs After Redesign)
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

# Sample data: conversions before and after redesign
before = [1, 0, 1, 0, 0, 1, 0, 0, 1, 0]  # 10 users
after  = [1, 1, 1, 0, 1, 1, 1, 0, 1, 1]  # 10 users

# Calculate conversion rates
conv_before = sum(before) / len(before)
conv_after = sum(after) / len(after)

# Perform two-proportion z-test
count = [sum(after), sum(before)]
nobs = [len(after), len(before)]
z_stat, p_val = proportions_ztest(count, nobs)

print(f"Conversion Before: {conv_before:.2f}")
print(f"Conversion After:  {conv_after:.2f}")
print(f"Z-statistic: {z_stat:.3f}, P-value: {p_val:.3f}")

if p_val < 0.05:
    print("Statistically significant improvement in conversion rate.")
else:
    print("No significant difference detected.")
