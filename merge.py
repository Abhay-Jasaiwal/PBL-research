import pandas as pd

aqi = pd.read_csv("Delhi_AQI_Dataset.csv")
aqi["Date"] = pd.to_datetime(aqi["Date"], dayfirst=True, errors="coerce")
aqi = aqi[["Date", "PM2.5"]]

weather = pd.read_csv("delhi_weather.csv")  # comma-separated, default

weather["Date"] = pd.to_datetime(dict(year=weather["YEAR"], month=weather["MO"], day=weather["DY"]))
weather = weather[["Date", "T2M", "RH2M", "WS2M", "PRECTOTCORR"]]

merged = pd.merge(aqi, weather, on="Date", how="inner")

merged.to_csv("Delhi_PM25_Weather.csv", index=False)
print("Merged dataset saved as 'Delhi_PM25_Weather.csv'")




