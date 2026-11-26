import json
from datetime import date, timedelta

with open("data/confidants.json") as f:
    data = json.load(f)

def window_open(window, day_str, weekday):
    if window["days"] is None or weekday not in window["days"]:
        return False
    if window["from"] is not None and day_str < window["from"]:
        return False
    if window["to"] is not None and day_str > window["to"]:
        return False
    return True

day = date(2016, 6, 1)
end = date(2016, 6, 30)

while day <= end:
    weekday = day.strftime("%a")
    day_str = day.isoformat()

    for c in data["confidants"]:
        for window in c["availability"]: 
            if window_open(window, day_str, weekday):
                print(day_str, weekday, c["name"])
                break
    day += timedelta(days=1)
