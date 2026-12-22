"""Telegraph Miner: weather intelligence via Open-Meteo (free, no key)."""
import json, urllib.request, urllib.parse
def geocode(city):
    q=urllib.parse.quote(city)
    with urllib.request.urlopen(f"https://geocoding-api.open-meteo.com/v1/search?name={q}&count=1&language=en",timeout=20) as r:
        d=json.load(r)
    res=d.get("results") or []
    return res[0] if res else None
def weather(city):
    g=geocode(city)
    if not g: return {"error":"city not found","city":city}
    url=("https://api.open-meteo.com/v1/forecast?latitude=%s&longitude=%s"
         "&current=temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m"
         "&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&forecast_days=3&timezone=auto")%(g["latitude"],g["longitude"])
    with urllib.request.urlopen(url,timeout=20) as r: d=json.load(r)
    return {"city":g["name"],"country":g.get("country"),"lat":g["latitude"],"lon":g["longitude"],
            "current":d.get("current"),"daily":d.get("daily"),"source":"Open-Meteo"}
if __name__=="__main__":
    import sys; print(json.dumps(weather(sys.argv[1] if len(sys.argv)>1 else "Kashan"),ensure_ascii=False,indent=1))
