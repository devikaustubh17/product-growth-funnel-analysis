# Product Growth Funnel Analysis Report

## Objective

The objective of this project was to analyze user behavior within a SaaS product funnel and identify opportunities to improve conversion to paid users.

The project simulates user activity data and performs funnel analysis, revenue estimation, and A/B testing.

---

## Dataset

The simulated dataset contains 10,000 users with the following features:

- user_id
- signup_date
- sessions
- lessons_completed
- trial_completed
- converted_to_paid
- monthly_revenue
- experiment_group

---

## Funnel Analysis

The product funnel follows this structure:

Visitors → Active Users → Trial Completed → Paid Users

Results from the simulation:

Active Users: 7576  
Trial Completed: 5988  
Paid Users: 2513  

This indicates a drop-off between trial and paid conversion.

---

## Revenue Metrics

Total Revenue: 74203

Average Revenue Per User (ARPU): 7.42

This metric helps evaluate the overall revenue efficiency of the product.

---

## A/B Testing Experiment

An A/B experiment was simulated to test a new onboarding experience.

Variant A  
Baseline onboarding experience.

Variant B  
Improved onboarding flow.

Conversion results:

Variant A Conversion: 25%  
Variant B Conversion: 30%

---

## Statistical Significance

A two-proportion z-test was used to evaluate the significance of the conversion difference.

Results:

Z Score: ~6  
P Value: < 0.05

Conclusion:

The improvement observed in Variant B is statistically significant.

This suggests that the improved onboarding experience should be rolled out to all users.

---

## Key Insights

Higher engagement leads to increased conversion probability.

Trial completion is a strong predictor of paid conversion.

Improving onboarding flow can significantly increase product revenue.

---

## Future Improvements

Further experiments can explore:

- Pricing experiments
- Feature usage impact
- Retention improvements
- Personalized onboarding