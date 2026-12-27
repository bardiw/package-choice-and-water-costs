import pandas as pd
from scipy.stats import shapiro, ttest_1samp

ALPHA = 0.05

# Load the water-cost data.
data = pd.read_csv("WaterCostData.csv")

# Check the variables for normality.
print(f"Total facilities: {len(data)}")
print("\nShapiro-Wilk test results:")
for column in ("Cost_before", "Cost_after", "Change", "Percentage_change"):
    statistic, p_value = shapiro(data[column])
    print(f"{column}: W = {statistic:.3f}, p = {p_value:.4f}")

# Test whether the mean percentage change is below zero.
percentage_change = data["Percentage_change"]
t_statistic, p_value = ttest_1samp(percentage_change, popmean=0, alternative="less")

print("\nPercentage-change results:")
print(f"Average percentage change = {percentage_change.mean() * 100:.2f}%")
print(f"Median percentage change = {percentage_change.median() * 100:.2f}%")
print(
    "\nOne-sample t-test for mean percentage change < 0 "
    f"(paired relative change): t({len(data) - 1}) = "
    f"{t_statistic:.3f}, one-sided p = {p_value:.4f}"
)

if p_value < ALPHA:
    print("Conclusion: reject H0 at alpha = 0.05; water costs show a significant reduction.")
else:
    print("Conclusion: do not reject H0 at alpha = 0.05.")
