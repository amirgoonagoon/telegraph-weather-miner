import json, urllib.request, urllib.parse
cities=["Kashan","Tehran","Isfahan","Shiraz","Mashhad","Tabriz","Ahvaz","Qom","Kerman","Yazd","Rasht","Bandar Abbas","Zahedan","Ardabil","Hamedan","Arak","Qazvin","Zanjan","Sari","Gorgan"]
items=[]
for c in cities:
    q=urllib.parse.quote(c)
    with urllib.request.urlopen(f"https://geocoding-api.open-meteo.com/v1/search?name={q}&count=1",timeout=20) as r: g=json.load(r)["results"][0]
    url=("https://api.open-meteo.com/v1/forecast?latitude=%s&longitude=%s&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&forecast_days=1&timezone=auto")%(g["latitude"],g["longitude"])
    with urllib.request.urlopen(url,timeout=20) as r: d=json.load(r)["daily"]
    items.append({"question":f"What are today's forecast max/min temperature and precipitation sum for {c}, Iran?",
      "reference_answer":{"date":d["time"][0],"temp_max_c":d["temperature_2m_max"][0],"temp_min_c":d["temperature_2m_min"][0],"precipitation_mm":d["precipitation_sum"][0]},
      "source":"Open-Meteo forecast API","mission":"06 Resources and Agriculture","verification":"Re-query Open-Meteo with city coordinates; allow ±1.5C / ±1mm tolerance for model updates."})
json.dump(items,open("/home/hatch/workspace/telegraph-miner/eval-material.json","w"),ensure_ascii=False,indent=1)
print(len(items),"items")
