from scipy.stats import norm
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

print("Growth Funnel Analysis Started")

num_users = 10000

user_ids = np.arange(1, num_users + 1)

start_date = datetime(2025,1,1)

signup_dates = [
    start_date + timedelta(days=np.random.randint(0,180))
    for _ in range(num_users)
]

sessions = np.random.poisson(lam=4, size=num_users)

lessons_completed = np.random.poisson(lam=3, size=num_users)

trial_completed = np.random.binomial(1,0.6,size=num_users)

converted_to_paid = np.random.binomial(1,0.25,size=num_users)

monthly_revenue = converted_to_paid * np.random.randint(10,50,size=num_users)

df = pd.DataFrame({
"user_id":user_ids,
"signup_date":signup_dates,
"sessions":sessions,
"lessons_completed":lessons_completed,
"trial_completed":trial_completed,
"converted_to_paid":converted_to_paid,
"monthly_revenue":monthly_revenue
})

df.to_csv("growth_dataset.csv",index=False)

print(df.head())

visitors = num_users
signups = num_users
active_users = (df["sessions"] > 2).sum()
trial_users = df["trial_completed"].sum()
paid_users = df["converted_to_paid"].sum()

print("\nProduct Funnel Metrics")

print("Visitors:", visitors)
print("Active Users:", active_users)
print("Trial Completed:", trial_users)
print("Paid Users:", paid_users)

total_revenue = df["monthly_revenue"].sum()

print("\nTotal Revenue:", total_revenue)

arpu = total_revenue / num_users

print("Average Revenue Per User:", arpu)

funnel = ["Visitors","Active","Trial","Paid"]

values = [visitors,active_users,trial_users,paid_users]

plt.figure(figsize=(8,5))

plt.bar(funnel,values)

plt.title("Product Conversion Funnel")

plt.savefig("visuals/conversion_funnel.png")

plt.show()

# Assign experiment groups
df["experiment_group"] = np.random.choice(["A","B"], size=num_users)

# Simulate conversion improvement for group B
df["converted_to_paid"] = np.where(
    df["experiment_group"] == "B",
    np.random.binomial(1,0.30,size=num_users),  # improved conversion
    np.random.binomial(1,0.25,size=num_users)   # baseline
)
plt.figure(figsize=(6,4))

# A/B Test Conversion Analysis
group_conversion = df.groupby("experiment_group")["converted_to_paid"].mean()

print("\nA/B Test Conversion Rates:")
print(group_conversion)

# Visualization
plt.figure(figsize=(6,4))

group_conversion.plot(kind="bar")

plt.title("A/B Test Conversion Rate")
plt.ylabel("Conversion Rate")

plt.savefig("visuals/ab_test_conversion.png")

plt.show()

# -------------------------------
# A/B Test Statistical Significance
# -------------------------------

group_counts = df.groupby("experiment_group")["converted_to_paid"].sum()
group_sizes = df.groupby("experiment_group")["converted_to_paid"].count()

success_A = group_counts["A"]
success_B = group_counts["B"]

n_A = group_sizes["A"]
n_B = group_sizes["B"]

p_A = success_A / n_A
p_B = success_B / n_B

p_pool = (success_A + success_B) / (n_A + n_B)

se = np.sqrt(p_pool * (1 - p_pool) * (1/n_A + 1/n_B))

z_score = (p_B - p_A) / se

p_value = 2 * (1 - norm.cdf(abs(z_score)))

print("\nA/B Test Statistical Results")
print("Conversion A:", p_A)
print("Conversion B:", p_B)
print("Z Score:", z_score)
print("P Value:", p_value)

if p_value < 0.05:
    print("Result: Statistically Significant")
else:
    print("Result: Not Statistically Significant")