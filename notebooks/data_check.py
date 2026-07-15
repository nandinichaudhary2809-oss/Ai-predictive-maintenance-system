import pandas as pd

df = pd.read_csv(r"C:\Users\Admin\OneDrive\Desktop\Ai predictive maintenance system\data\ai4i2020.csv")

print("Rows and Columns:")
print(df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nMachine Failure Count:")
print(df["Machine failure"].value_counts())
