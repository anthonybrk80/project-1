rain_total = 0.0
wind_total = 0.0
count = 0
rain = float(input())
while rain != -1.0:
    wind = float(input())
    rain_total = rain_total + rain
    wind_total = wind_total + wind
    count = count + 1
    rain = float(input())
avg_rain = rain_total / count
avg_wind = wind_total / count
severity = (avg_rain * 10) + avg_wind
print("The average rain is", round(avg_rain, 1), "inches")
print("The average wind is", round(avg_wind, 1), "mph")
print("The weather severity for these", count, "readings is:", round(severity, 1))
