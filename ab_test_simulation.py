import numpy as np
from scipy import stats

# Simulate 1000 users in Group A (Old Version) and 1000 in Group B (New Version)
group_a_conv = np.random.binomial(1, 0.10, 1000) # 10% conversion
group_b_conv = np.random.binomial(1, 0.13, 1000) # 13% conversion

# Calculate the P-Value (The probability that this happened by chance)
t_stat, p_val = stats.ttest_ind(group_a_conv, group_b_conv)

print(f"Group A Conversion: {group_a_conv.mean()*100:.1f}%")
print(f"Group B Conversion: {group_b_conv.mean()*100:.1f}%")
print(f"---")
print(f"P-Value: {p_val:.4f}")

if p_val < 0.05:
    print("✅ RESULT: Statistically Significant! Launch the new feature.")
else:
    print("❌ RESULT: Not Significant. Keep testing.")