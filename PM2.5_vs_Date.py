import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("../Delhi_PM25_Weather_Events.csv")

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date")

# 30-day moving average
df["PM25_30D_Avg"] = df["PM2.5"].rolling(window=30).mean()

plt.figure(figsize=(16,7))

plt.plot(df["Date"], df["PM2.5"],
         color="lightgrey", linewidth=0.7,
         label="Daily PM2.5")

plt.plot(df["Date"], df["PM25_30D_Avg"],
         color="red", linewidth=2.5,
         label="30-Day Moving Average")

plt.title("PM2.5 Concentration in Delhi (2018–2024)", fontsize=18, pad=20)
plt.xlabel("Year", fontsize=14)
plt.ylabel("PM2.5 (µg/m³)", fontsize=14)

plt.legend(fontsize=12)
plt.grid(alpha=0.3)

#  FIX CUTTING ISSUE
plt.subplots_adjust(left=0.12, right=0.98, top=0.90, bottom=0.12)

plt.show()
