
import numpy as np
import pandas as pd

members = pd.DataFrame({
    "age": [25, 32, 28, 45, 32, 38, 29, 25],
    "plan": ["Basic", "Premium", "Basic", "Premium",
             "Premium", "Basic", "Premium", "Basic"],
    "visits_per_week": [3, 5, np.nan, 4, 5, np.nan, 6, 3],
    "renewed": [0, 1, 0, 1, 1, 0, 1, 0]
})

print("Original Data:")
print(members)

print("")
print("Missing Values:")
print(members.isnull().sum())

median = members["visits_per_week"].median()
members["visits_per_week"] = members["visits_per_week"].fillna(median)

print("")
print("Data After Filling Missing Values:")
print(members)

members = members.drop_duplicates()

print("")
print("Shape After Cleaning:")
print(members.shape)

members["plan"] = members["plan"].map({"Basic": 0, "Premium": 1})

print("")
print("Data After Encoding:")
print(members)

X = members.drop("renewed", axis=1).values
y = members["renewed"].values

print("")
print("X Shape:", X.shape)
print("y Shape:", y.shape)

print("")
print("First Two Rows of X:")
print(X[:2])

print("")
print("Renewal Counts:")
print(members["renewed"].value_counts())
