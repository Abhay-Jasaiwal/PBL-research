import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Delhi_PM25_Weather_Events.csv")
df["Date"] = pd.to_datetime(df["Date"])

df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month

results = []

for year in sorted(df["Year"].unique()):
    
    yearly_data = df[df["Year"] == year]
    yearly_avg = yearly_data["PM2.5"].mean()
    
    # Crop burning season = Oct (10) & Nov (11)
    crop_season = yearly_data[yearly_data["Month"].isin([10,11])]
    
    if not crop_season.empty:
        crop_avg = crop_season["PM2.5"].mean()
        results.append([year, yearly_avg, crop_avg])

# Create dataframe
crop_df = pd.DataFrame(results, columns=["Year", "Yearly_Avg", "CropBurn_Avg"])

# Plot
x = range(len(crop_df))

plt.figure(figsize=(10,6))
plt.bar(x, crop_df["Yearly_Avg"], width=0.4, label="Yearly Average")
plt.bar([i + 0.4 for i in x], crop_df["CropBurn_Avg"], width=0.4, label="Crop Burning Season (Oct–Nov)")

plt.xticks([i + 0.2 for i in x], crop_df["Year"])
plt.title("Crop Burning Season PM2.5 vs Annual Average")
plt.xlabel("Year")
plt.ylabel("PM2.5")
plt.legend()
plt.grid(axis='y')

plt.show()
