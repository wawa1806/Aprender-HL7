import requests

BASE = "https://hapi.fhir.org/baseR4"
HEADERS = {"Accept": "application/fhir+json"}

# 1) Conseguir un id válido: search que trae 1 Patient (devuelve un bundle)
busqueda = requests.get(f"{BASE}/Patient?_count=1", headers=HEADERS).json()

print("Tipo de respuesta del search:", busqueda["resourceType"]) # ->Bundle
entradas = busqueda.get("entry", [])
if not entradas:
    raise SystemExit("Servidor no devolvió ningún paciente")

patient_id = entradas[0]["resource"]["id"]
print("ID del paciente encontrado:", patient_id)   

# 2) READ real: traer el paciente por su id
r = requests.get(f"{BASE}/Patient/{patient_id}", headers=HEADERS)

print("\nStatus code:", r.status_code) #Debe ser 200
paciente = r.json()
print("resourceType:", paciente["resourceType"]) # -> Patient
print("id", paciente["id"])
print("versionId", paciente.get("meta", {}).get("versionId"))
print("lastUpdated", paciente.get("meta", {}).get("lastUpdated"))

# 3) Probar un id que no existe -> 404
r404 = requests.get(f"{BASE}/Patient/id-no-existe-999", headers=HEADERS)
print("\nStatus code de un id inexistente:", r404.status_code) #Debe ser 404