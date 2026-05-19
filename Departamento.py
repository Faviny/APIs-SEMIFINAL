# ===============================
# departamentos.py
# ===============================

import json
import requests

response = requests.get("https://api-colombia.com/api/v1/Department")

departamentos = json.loads(response.content)

for depto in departamentos:

    print("*" * 20)

    print("Departamento:", depto["name"])
    print("Descripción:", depto["description"])
    print("Capital:", depto["cityCapital"]["name"])
    print("Descripción capital:", depto["cityCapital"]["description"])