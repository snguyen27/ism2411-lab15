
#-------------Self-Assessment-----------

#1. Someone could understand the main finding in 10 seconds by looking at the four charts. 
# I don't think I would change anything about the 4 charts because they are relatively easy to understand already.

#2.  Exercise 1: Region South had the highest revenue of $605,454.95, which was 28.61% above the average regional revenue.
#   Ex 2: Month 12 had the highest revenue of $199,684.11,
#         which was 26.48% above average monthly revenue.
#   Ex 3:  The mean order size was $409.32 and the median
# order size was $144.99. The distribution was right-skewed.

#3. The thing that make this lab especially difficult for me is nothing really relates to the instruction, but when I was doing this, 
# having to install matplotlib and seaborn did confuse me a little. 

#------------SETUP----------------

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.head())
print(df.info())

#-----------Exercise 1------------

by_region = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

print(by_region)

plt.figure(figsize=(8,5))
plt.bar(by_region["region"], by_region["revenue"], color="cornflowerblue")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()



#----------Exercise 2-------------

df["month"] = df["order_date"].dt.month

by_month = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
    .reset_index()
)

print(by_month)

average_revenue = by_month["revenue"].mean()
peak_month = by_month.loc[by_month["revenue"].idxmax()]

percentage_above_average = (
    (peak_month["revenue"] - average_revenue)
    / average_revenue * 100
)

print(by_month)
print("Average monthly revenue:", average_revenue)
print("Peak month:", int(peak_month["month"]))
print("Percentage above average:", percentage_above_average)

plt.figure(figsize=(10,5))

plt.plot(
    by_month["month"],
    by_month["revenue"],
    marker="o",
    color="green"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))

plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()


# The peak month was December (Month 12), with revenue 26.48% above average.

#-----------Exercise 3-----------

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print("Mean order size:", mean_order)
print("Median order size:", median_order)

skewness = df["revenue"].skew()

if skewness > 0.5:
    distribution = "right-skewed"
    explanation = "The mean is pulled upward by unusually large orders, so the median may better represent a typical order."
elif skewness < -0.5:
    distribution = "left-skewed"
    explanation = "The mean is pulled downward by unusually small orders, so the median may better represent a typical order."
else:
    distribution = "approximately symmetric"
    explanation = "The mean and median should be relatively similar representations of a typical order."

print("Distribution:", distribution)
print(explanation)

#Create a histogram
plt.figure(figsize=(8, 5))

plt.hist(df["revenue"], bins=20, color="orange", edgecolor= "black")

plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")

plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

# The distribution is right-skewed, meaning the mean is pulled upward by unusually large orders, so the median may better represent a typical order. 

#-----------Exercise 4-----------

# A question I find interesting: 
#       -Which product category has the most revenue?

by_category = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

print(by_category)

# A bar chart is appropriate in this situation because it allows us to compare total revenue across different product categories.

plt.figure(figsize=(9,5))

plt.bar(
    by_category["product_category"],
    by_category["revenue"],
    color="purple"
)

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=30)

plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# The product category with the highest revenue was electronics.

#----------Exercise 5-----------

sns.set_theme(style="whitegrid")

plt.figure(figsize=(8, 5))

sns.barplot(
    data=by_region,
    x="region",
    y="revenue",
    color="cornflowerblue"
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# A differnce about Seaborn is that Seaborn provides built-in chart styling, such as gridlines, with less customization code. 

#-----------Exercise 6-----------

by_region_q6 = (
    df.groupby("region")
    .agg({
        "revenue": "sum",
        "order_id": "count"
    })
    .reset_index()
)

by_region_q6["aov"] = (
    by_region_q6["revenue"] / by_region_q6["order_id"]
)

print(by_region_q6)

most_orders = by_region_q6.loc[
    by_region_q6["order_id"].idxmax()
]

highest_aov = by_region_q6.loc[
    by_region_q6["aov"].idxmax()
]

print("Most orders:", most_orders["region"])
print("Highest average order value:", highest_aov["region"])

# The region with the most orders was the South.
# The region with the highest average order value was the North.