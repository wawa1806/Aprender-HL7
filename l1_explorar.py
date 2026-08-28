import requests

BASE = "https://hapi.fhir.org/baseR4"

# Accept para respuesta en formato JSON de FHIR
r = requests.get(f"{BASE}/metadata", 
                 headers={"Accept": "application/fhir+json"})

cap = r.json()

print("resourceType:", cap["resourceType"])
print("fhirVersion:", cap["fhirVersion"])

#Extraer lista de resources soportadas
resources = [
    res["type"]
    for rest in cap.get("rest", [])
    for res in rest.get("resource", [])
]

print(f"\nEl servidor soporta {len(resources)} resource types.")
print("Algunos:", sorted(resources)[:15])