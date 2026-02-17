import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Delhi_PM25_Weather_Events.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Create Diwali flag
df["Diwali"] = df["Event"].str.contains("Diwali", case=False, na=False)

df["Year"] = df["Date"].dt.year

results = []

for year in sorted(df["Year"].unique()):
    
    yearly_data = df[df["Year"] == year]
    yearly_avg = yearly_data["PM2.5"].mean()
    
    diwali_day = yearly_data[yearly_data["Diwali"] == True]
    
    if not diwali_day.empty:
        diwali_date = diwali_day.iloc[0]["Date"]
        
        window = df[(df["Date"] >= diwali_date - pd.Timedelta(days=3)) &
                    (df["Date"] <= diwali_date + pd.Timedelta(days=3))]
        
        diwali_avg = window["PM2.5"].mean()
        
        label = f"{year}"
        results.append([label, yearly_avg, diwali_avg])

# Create dataframe
comparison_df = pd.DataFrame(results, columns=["Year", "Yearly_Avg", "Diwali_Avg"])

# Plot
x = range(len(comparison_df))

plt.figure(figsize=(10,6))
plt.bar(x, comparison_df["Yearly_Avg"], width=0.4, label="Yearly Average")
plt.bar([i + 0.4 for i in x], comparison_df["Diwali_Avg"], width=0.4, label="Diwali (±3 Days)")

plt.xticks([i + 0.2 for i in x], comparison_df["Year"])
plt.title("Diwali PM2.5 vs Annual Average")
plt.xlabel("Year")
plt.ylabel("PM2.5")
plt.legend()
plt.grid(axis='y')

plt.show()
