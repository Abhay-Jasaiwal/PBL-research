import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("Delhi_PM25_Weather_Events.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Function to create descriptive scatter plot
def weather_scatter(x_col, x_label):
    
    correlation = df["PM2.5"].corr(df[x_col])
    
    plt.figure(figsize=(8,6))
    sns.regplot(
        x=df[x_col],
        y=df["PM2.5"],
        scatter_kws={'alpha':0.4},
        line_kws={'color':'red'}
    )
    
    plt.title(f"PM2.5 vs {x_label}\nCorrelation = {correlation:.2f}")
    plt.xlabel(x_label)
    plt.ylabel("PM2.5 (µg/m³)")
    plt.grid(True)
    plt.show()

# Temperature
weather_scatter("T2M", "Temperature (°C)")

# Humidity
weather_scatter("RH2M", "Relative Humidity (%)")

# Wind Speed
weather_scatter("WS2M", "Wind Speed (m/s)")

# Rainfall
weather_scatter("PRECTOTCORR", "Rainfall (mm/day)")
