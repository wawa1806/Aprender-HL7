import requests

BASE = "https://hapi.fhir.org/baseR4"
HEADERS = {"Accept": "application/fhir+json"}

def search(resource_type, **params):
    """hace un search y devuelve la lista de resources del Bundle"""
    r = requests.get(f"{BASE}/{resource_type}", params=params, headers=HEADERS)
    r.raise_for_status()  # lanza excepción si status code != 200
    bundle = r.json()
    # 'total' puede venir o no; las entradas están en 'entry'
    entradas = bundle.get("entry", [])
    return bundle, [e["resource"] for e in entradas]

# 1) Buscar hasta 5 pacientes mujeres
bundle, pacientes = search("Patient", gender="female", _count=5)
print("resourceType:", bundle["resourceType"]) # -> Bundle
print("type:", bundle.get("type"))
print("total (si el servidor lo da):", bundle.get("total"))
print(f"Total pacientes {len(pacientes)} pacientes\n")

for p in pacientes:
    nombre = p.get("name", [{}])[0]
    familia = nombre.get("family", "-")
    print(f" - id={p['id']:>8} gender={p.get('gender', '-'):7} family={familia}")

# 2) Bundle trae 'link' con paginación
links = {l["relation"]: l["url"] for l in bundle.get("link", [])}
print("\nHay página siguiente?", "next" in links)
##Prueba de búsqueda por apellido (family)
bundle, pacientes = search("Patient", family="Smith", _count=5)

print(f"Total pacientes {len(pacientes)} pacientes\n")

for p in pacientes:
    nombre = p.get("name", [{}])[0]
    familia = nombre.get("family", "-")
    print(f" - id={p['id']:>8} gender={p.get('gender', '-'):7} family={familia}")
## Prueba de ordenamiento por fecha de nacimiento (birthdate)
bundle, pacientes = search("Patient", _count=3, _sort="birthdate")

print(f"Total pacientes {len(pacientes)} pacientes\n")

for p in pacientes:
    nombre = p.get("name", [{}])[0]
    familia = nombre.get("family", "-")
    print(f" - id={p['id']:>8} gender={p.get('gender', '-'):7} family={familia}")
