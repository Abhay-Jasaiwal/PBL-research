import pandas as pd

df = pd.read_csv("Delhi_AQI_Dataset.csv")

df["Date"] = pd.to_datetime(df["Date"], format="%d/%m/%y")
clean_df = df[["Date", "PM2.5"]].copy()

clean_df = clean_df.sort_values("Date")
clean_df.to_csv("delhi_pm25_cleaned.csv", index=False)

print("PM2.5 sorted.")
