
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

np.random.seed(3)

houses = pd.DataFrame({
    "area": np.random.randint(800, 2501, 30),
    "bedrooms": np.random.randint(1, 5, 30),
    "noise": np.random.randint(-20, 21, 30)
})

houses["price"] = houses["area"] // 20 + houses["bedrooms"] * 8 + houses["noise"]

houses = houses.drop("noise", axis=1)

print("First Three Houses:")
print(houses.head(3))

print("\nCorrelation with Price:")
print(houses.corr()["price"])

print("\nAverage Price by Bedrooms:")
print(houses.groupby("bedrooms")["price"].mean())

print("\nLarge Houses:")
print(len(houses[(houses["area"] > 2000) & (houses["bedrooms"] >= 3)]))

print("\nThree Most Expensive Houses:")
print(houses.sort_values("price", ascending=False).head(3))

X = houses[["area", "bedrooms"]]
y = houses["price"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=1
)

print("\nTraining Shape:", X_train.shape)
print("Testing Shape:", X_test.shape)

print(houses.sort_values("price").head(1))