# Product Growth & Conversion Funnel Analysis

## Project Overview

This project simulates user behavior on a SaaS learning platform and analyzes product growth metrics using Python.

The analysis focuses on understanding how users move through the product funnel, identifying drop-off points, and evaluating experiments that aim to improve conversion to paid users.

The project also includes an A/B testing simulation and statistical significance testing to evaluate whether product changes lead to meaningful improvements.

---

## Objectives

* Simulate user activity data for a SaaS platform
* Analyze the product conversion funnel
* Evaluate user engagement and revenue metrics
* Simulate an A/B test for onboarding improvements
* Perform statistical significance testing to validate experiment results

---

## Dataset Features

The simulated dataset contains 10,000 users with the following attributes:

* user_id
* signup_date
* sessions
* lessons_completed
* trial_completed
* converted_to_paid
* monthly_revenue
* experiment_group

---

## Technologies Used

Python
Pandas
NumPy
Matplotlib
SciPy

---

## Product Funnel Analysis

The product funnel follows this flow:

Visitors → Active Users → Trial Completed → Paid Users

Key metrics from the simulation:

Active Users: 7576
Trial Completed: 5988
Paid Users: 2513

This analysis highlights the drop-off points in the user journey and helps identify where product improvements may be needed.

### Funnel Visualization

![Conversion Funnel](visuals/conversion_funnel.png)

---

## Revenue Analysis

Total Revenue: 74203

Average Revenue Per User (ARPU): 7.42

These metrics help evaluate the revenue efficiency of the platform and provide insight into how engagement translates into monetization.

---

## A/B Testing Simulation

An A/B experiment was simulated to test whether an improved onboarding experience increases the likelihood of users converting to paid subscribers.

Variant A
Baseline onboarding experience.

Variant B
Improved onboarding flow designed to increase user engagement.

### Conversion Results

Variant A Conversion Rate: ~25%
Variant B Conversion Rate: ~30%

### A/B Test Visualization

![A/B Test Conversion](visuals/ab_test_conversion.png)

---

## Statistical Significance Testing

A two-proportion z-test was used to determine whether the difference in conversion rates between the two variants is statistically significant.

Example results from the experiment:

Conversion A: 0.25
Conversion B: 0.30
Z Score: ~6
P Value: < 0.05

Conclusion:

The increase in conversion rate observed in Variant B is statistically significant. This suggests that the improved onboarding experience has a meaningful impact on user conversion and could be rolled out to all users.

---

## Key Insights

* Higher user engagement increases the probability of paid conversion.
* Trial completion is a strong indicator of purchase intent.
* Product onboarding improvements can significantly improve conversion rates.
* A/B testing combined with statistical testing helps validate product decisions.

---

## Project Structure

Project3_Product_Growth_Analytics

growth_funnel_analysis.py
growth_dataset.csv
README.md

visuals
 conversion_funnel.png
 ab_test_conversion.png

report
 growth_funnel_report.md

---

## Future Improvements

Possible extensions of this project include:

* Retention cohort analysis
* Pricing strategy experiments
* Feature usage analysis
* Customer lifetime value modeling
* Multi-variant experiment simulations

---

