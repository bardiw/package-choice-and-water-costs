# Package choice and water costs

Two hypothesis tests for Statistical Methods in Business Analytics, Exercise 2 (2026). The [answer sheet](SMBA26-Exercises-2-Answer.pdf) explains the results.

## 2.1 Do households choose different package sizes?

Among 310 households, package choice varied by household type (chi-square = 12.959, 6 degrees of freedom, p = 0.0437). Single adults under 65 chose 100 g packages more often than expected and 250 g packages less often. Adults with children chose 100 g packages less often than expected.

## 2.2 Did water costs fall after installation?

Across 12 facilities, the average percentage change in water costs was -7.96%. A one-sided t-test on the percentage changes gave t(11) = -2.672 and p = 0.0109. Each facility contributed one percentage change, so facilities with higher initial costs did not dominate the average.

## Run the analyses

The repository includes [package choices for 310 households](PackageChoiceData.csv) and [water costs for 12 facilities](WaterCostData.csv). Run these commands from the project directory.

```sh
python -m pip install numpy pandas scipy
python household_package_choice.py
python water_cost_reduction.py
```
