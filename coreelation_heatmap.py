import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Delhi_PM25_Weather_Events.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Create event flags
df["Diwali"] = df["Event"].str.contains("Diwali", case=False, na=False).astype(int)
df["CropBurn"] = df["Event"].str.contains("Crop", case=False, na=False).astype(int)
df["Winter"] = df["Event"].str.contains("Winter", case=False, na=False).astype(int)
df["OddEven"] = df["Event"].str.contains("Odd", case=False, na=False).astype(int)

numeric_df = df[[
    "PM2.5",
    "T2M",
    "RH2M",
    "WS2M",
    "PRECTOTCORR",
    "Diwali",
    "CropBurn",
    "Winter",
    "OddEven"
]]

numeric_df.columns = [
    "PM2.5",
    "Temp",
    "Humidity",
    "Wind",
    "Rain",
    "Diwali",
    "CropBurn",
    "Winter",
    "OddEven"
]

corr_matrix = numeric_df.corr()

plt.figure(figsize=(14,12))

ax = sns.heatmap(
    corr_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    linewidths=1,
    square=True,
    annot_kws={"size": 10}
)

plt.title("Correlation Heatmap (PM2.5, Weather & Events)", fontsize=18, pad=20)

plt.xticks(rotation=90, fontsize=12)
plt.yticks(rotation=0, fontsize=12)

# Adjust margins manually
plt.subplots_adjust(top=0.92, bottom=0.2, left=0.2)

plt.show()
