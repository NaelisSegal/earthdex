"""How cold was it at the lake? Daily values from a weather model (ERA5, through Open-Meteo), not a thermometer."""
import json
import urllib.error
import urllib.request

from common import read_table, write_table

LAT, LON, HEIGHT = 76.789, -25.33, 1130  # the lake ice, metres above sea level
FALL = ("2024-03-27", "2024-04-05")


def download():
    address = ("https://archive-api.open-meteo.com/v1/archive?"
               f"latitude={LAT}&longitude={LON}&elevation={HEIGHT}&start_date=2024-03-13&end_date=2024-04-10"
               "&daily=temperature_2m_mean,temperature_2m_max&timezone=UTC&models=era5")
    with urllib.request.urlopen(address, timeout=90) as reply:
        daily = json.load(reply)["daily"]
    rows = [dict(date=date, mean_c=mean, highest_c=high) for date, mean, high in
            zip(daily["time"], daily["temperature_2m_mean"], daily["temperature_2m_max"])]
    write_table("temperature.csv", rows)


def main():
    source = "weather model"
    try:
        download()
    except urllib.error.URLError as problem:  # the free service has a daily limit
        source = f"weather model, from the saved table because the server said: {problem}"
    rows = [dict(date=row["date"], mean_c=float(row["mean_c"]), highest_c=float(row["highest_c"]))
            for row in read_table("temperature.csv")]
    during = [row for row in rows if FALL[0] <= row["date"] <= FALL[1]]
    before = [row for row in rows if row["date"] < FALL[0]]
    print(f"THE COLD AT THE LAKE ({source})")
    for name, days in (("before", before), ("during", during)):
        print(f"  {name} the fall, {days[0]['date']} to {days[-1]['date']}: daily averages "
              f"{min(d['mean_c'] for d in days):.0f} to {max(d['mean_c'] for d in days):.0f} C, "
              f"warmest hour {max(d['highest_c'] for d in days):.0f} C")


if __name__ == "__main__":
    main()
