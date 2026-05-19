# ===============================
# regiones.py
# ===============================

import json
import requests

response = requests.get("https://api-colombia.com/api/v1/Region")

regiones = json.loads(response.content)

for region in regiones:

    print("*" * 20)

    print("Región:", region["name"])
    print("Descripción:", region["description"])