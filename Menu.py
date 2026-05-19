import json
import requests


while True:

    print("\n" + "*" * 20)
    print("1. Información de Colombia")
    print("2. Departamentos")
    print("3. Regiones")
    print("4. Atracciones Turísticas")
    print("5. Salir")

    opcion = input("Seleccione una opción: ")


    # ===============================
    # INFORMACIÓN DE COLOMBIA
    # ===============================

    if opcion == "1":

        response = requests.get("https://api-colombia.com/api/v1/Country/Colombia")

        country = json.loads(response.content)

        print("*" * 20)

        print("Nombre:", country["name"])
        print("Descripción:", country["description"])
        print("Código moneda:", country["currencyCode"])


    # ===============================
    # DEPARTAMENTOS
    # ===============================

    elif opcion == "2":

        response = requests.get("https://api-colombia.com/api/v1/Department")

        departments = json.loads(response.content)

        for depto in departments:

            print("*" * 20)

            print("Departamento:", depto["name"])
            print("Capital:", depto["cityCapital"]["name"])


    # ===============================
    # REGIONES
    # ===============================

    elif opcion == "3":

        response = requests.get("https://api-colombia.com/api/v1/Region")

        regions = json.loads(response.content)

        for region in regions:

            print("*" * 20)

            print("Región:", region["name"])
            print("Descripción:", region["description"])


    # ===============================
    # ATRACCIONES
    # ===============================

    elif opcion == "4":

        response = requests.get("https://api-colombia.com/api/v1/TouristicAttraction")

        attractions = json.loads(response.content)

        for attraction in attractions:

            print("*" * 20)

            print("Nombre:", attraction["name"])
            print("Ciudad:", attraction["city"]["name"])


    # ===============================
    # SALIR
    # ===============================

    elif opcion == "5":

        print("Programa finalizado")
        break


    else:

        print("Opción inválida")