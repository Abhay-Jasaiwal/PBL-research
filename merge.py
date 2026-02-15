import pandas as pd

# ---------------------------
# 1️⃣ Load AQI / PM2.5 dataset
# ---------------------------
aqi = pd.read_csv("Delhi_AQI_Dataset.csv")
aqi["Date"] = pd.to_datetime(aqi["Date"], dayfirst=True, errors="coerce")
aqi = aqi[["Date", "PM2.5"]]

# ---------------------------
# 2️⃣ Load NASA POWER CSV
# ---------------------------
weather = pd.read_csv("delhi_weather.csv")  # comma-separated, default

# Create proper Date column from YEAR, MO, DY
weather["Date"] = pd.to_datetime(dict(year=weather["YEAR"], month=weather["MO"], day=weather["DY"]))

# Keep only relevant columns
weather = weather[["Date", "T2M", "RH2M", "WS2M", "PRECTOTCORR"]]

# ---------------------------
# 3️⃣ Merge AQI and Weather
# ---------------------------
merged = pd.merge(aqi, weather, on="Date", how="inner")

# ---------------------------
# 4️⃣ Save final CSV
# ---------------------------
merged.to_csv("Delhi_PM25_Weather.csv", index=False)
print("✅ Merged dataset saved as 'Delhi_PM25_Weather.csv'")




