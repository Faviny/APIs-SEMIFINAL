# ===============================
# moneda.py
# ===============================

import json
import requests

response = requests.get("https://api-colombia.com/api/v1/Country/Colombia")

country = json.loads(response.content)

print("*" * 20)
print("Nombre:", country["name"])
print("Descripción:", country["description"])
print("Código moneda:", country["currencyCode"])
