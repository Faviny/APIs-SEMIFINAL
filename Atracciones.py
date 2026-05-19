# ===============================
# atracciones.py
# ===============================

import json
import requests

response = requests.get("https://api-colombia.com/api/v1/TouristicAttraction")

touristic_attractions = json.loads(response.content)

for attraction in touristic_attractions:

    print("*" * 20)

    print("Nombre:", attraction["name"])
    print("Ciudad:", attraction["city"]["name"])