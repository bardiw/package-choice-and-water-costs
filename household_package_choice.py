import numpy as np
import pandas as pd
from scipy.stats import chi2_contingency


ALPHA = 0.05
RESIDUAL_CUTOFF = 1.96

# Load the data and create the contingency table
data = pd.read_csv("PackageChoiceData.csv")
table = pd.crosstab(data["Household_type"], data["Package_choice"])

# Run the chi-square test
chi2, p_value, degrees_of_freedom, expected = chi2_contingency(table)
expected_table = pd.DataFrame(expected, index=table.index, columns=table.columns)
row_percentages = table.div(table.sum(axis=1), axis=0).mul(100)

# Compute adjusted residuals for each table cell
total = table.to_numpy().sum()
row_proportions = table.sum(axis=1).to_numpy()[:, None] / total
column_proportions = table.sum(axis=0).to_numpy()[None, :] / total
adjusted_residuals = (table.to_numpy() - expected) / np.sqrt(
    expected * (1 - row_proportions) * (1 - column_proportions)
)
residual_table = pd.DataFrame(adjusted_residuals, index=table.index, columns=table.columns)

cramers_v = np.sqrt(chi2 / (total * min(table.shape[0] - 1, table.shape[1] - 1)))

print(f"Total households: {total}")
print("\nObserved counts:")
print(table.to_string())
print("\nExpected counts assuming independence:")
print(expected_table.round(3).to_string())
print("\nPackage choices by household type (%):")
print(row_percentages.round(1).to_string())
print("\nAdjusted standardized residuals:")
print(residual_table.round(3).to_string())
print(
    f"\nChi-square independence test: chi2({degrees_of_freedom}) = {chi2:.3f}, "
    f"p = {p_value:.4f}"
)
print(f"Cramer's V = {cramers_v:.3f}")
print(f"Minimum expected frequency = {expected_table.to_numpy().min():.3f}")

if p_value < ALPHA:
    print("Conclusion: reject H0 at alpha = 0.05; package choices differ by household type.")
else:
    print("Conclusion: do not reject H0 at alpha = 0.05.")

notable = residual_table.stack()
notable = notable[notable.abs() > RESIDUAL_CUTOFF]
print("\nCells with large adjusted residuals (|z| > 1.96):")
for (household, package), residual in notable.items():
    direction = "more" if residual > 0 else "fewer"
    print(f"- {household}: {direction} {package} choices than expected (z = {residual:.3f}).")
