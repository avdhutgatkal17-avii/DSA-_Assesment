import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("students.csv")

# 1. Extract StudyHours and Marks as NumPy arrays
study = df["StudyHours"].to_numpy()
marks = df["Marks"].to_numpy()

print("Study Hours:", study)
print("Marks:", marks)

# 2. Detect missing values
print("Missing Study Hours:", df["StudyHours"].isnull().sum())
print("Missing Marks:", df["Marks"].isnull().sum())

# 3. Fill missing marks with median
median_marks = df["Marks"].median()
df["Marks"] = df["Marks"].fillna(median_marks)

print("After filling missing values:")
print(df["Marks"])

# 4. Rank students by marks
df["Rank"] = df["Marks"].rank(ascending=False, method="dense")

print(df.sort_values("Rank"))

# 5. Scatter plot
plt.scatter(df["StudyHours"], df["Marks"])
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.grid()
plt.show()
