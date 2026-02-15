import pandas as pd
from datetime import timedelta

# ---------------------------
# 1️⃣ Load merged dataset
# ---------------------------
df = pd.read_csv("Delhi_PM25_Weather.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Initialize Event column
df["Event"] = ""

# ---------------------------
# 2️⃣ Diwali: 15 days before and after each year
# ---------------------------
diwali_dates = [
    "2018-11-07",
    "2019-10-27",
    "2020-11-14",
    "2021-11-04",
    "2022-10-24",
    "2023-11-12"
]

for d in pd.to_datetime(diwali_dates):
    start = d - timedelta(days=15)
    end = d + timedelta(days=15)
    df.loc[(df["Date"] >= start) & (df["Date"] <= end), "Event"] += "Diwali; "

# ---------------------------
# 3️⃣ Crop Burning: October-November every year
# ---------------------------
df.loc[df["Date"].dt.month.isin([10, 11]), "Event"] += "Crop Burning; "

# ---------------------------
# 4️⃣ Winter Inversion: December to February
# ---------------------------
df.loc[df["Date"].dt.month.isin([12, 1, 2]), "Event"] += "Winter Inversion; "

# ---------------------------
# 5️⃣ Odd-Even Policy: Historical periods
# ---------------------------
odd_even_periods = [
    ("2016-01-01", "2016-01-15"),
    ("2016-04-15", "2016-04-30"),
    ("2017-11-13", "2017-11-17"),
    ("2019-11-04", "2019-11-15"),
    ("2023-11-13", "2023-11-20")
]

for start_str, end_str in odd_even_periods:
    start = pd.to_datetime(start_str)
    end = pd.to_datetime(end_str)
    df.loc[(df["Date"] >= start) & (df["Date"] <= end), "Event"] += "Odd-Even Policy; "

# ---------------------------
# 6️⃣ Save the updated dataset
# ---------------------------
df.to_csv("Delhi_PM25_Weather_Events.csv", index=False)
print("✅ All events added and saved as 'Delhi_PM25_Weather_Events.csv'")
