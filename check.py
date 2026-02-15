import pandas as pd

merged = pd.read_csv("Delhi_PM25_Weather.csv")
print(merged.head())
print(merged.describe())