import requests

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json"
}

def fetch_trains():
    url = "https://eticket.railway.uz/api/v3/handbook/trains/list"
    r = requests.get(url, headers=HEADERS, timeout=10)
    r.raise_for_status()

    data = r.json()
    result = []

    for t in data.get("data", []):
        result.append({
            "train_number": t.get("trainNumber", "—"),
            "route": t.get("route", "—"),
            "departure_time": t.get("departureTime", "—")
        })

    return result
