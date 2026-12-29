# Import required libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read the CSV file
df = pd.read_csv("tips.csv")

# Display first 5 records
print("Original Dataset:")
print(df.head())


# 1. Extract total_bill and tip as NumPy arrays (2 Marks)

total_bill = df["total_bill"].to_numpy()
tip = df["tip"].to_numpy()

print("\nTotal Bill Array:")
print(total_bill)

print("\nTip Array:")
print(tip)


# 2. Detect missing values in tip and total_bill (5 Marks)

print("\nMissing Values:")

print("Missing values in total_bill:", df["total_bill"].isnull().sum())

print("Missing values in tip:", df["tip"].isnull().sum())


# 3. Fill missing tip values with the median (5 Marks)

median_tip = df["tip"].median()

df["tip"] = df["tip"].fillna(median_tip)

print("\nMedian Tip:", median_tip)

print("\nTip column after filling missing values:")
print(df["tip"])


# 4. Rank customers by tip percentage (5 Marks)

# Calculate tip percentage
df["tip_percentage"] = (df["tip"] / df["total_bill"]) * 100

# Rank customers based on tip percentage
df["rank"] = df["tip_percentage"].rank(
    ascending=False,
    method="dense"
)

# Sort customers by rank
ranked_customers = df.sort_values("rank")

print("\nCustomers Ranked by Tip Percentage:")
print(ranked_customers[["total_bill", "tip", "tip_percentage", "rank"]])


# 5. Scatter plot: total_bill vs tip (8 Marks)

plt.figure(figsize=(8, 5))

plt.scatter(
    df["total_bill"],
    df["tip"],
    color="blue",
    marker="o"
)

plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.title("Total Bill vs Tip")

plt.grid(True)

plt.show()
