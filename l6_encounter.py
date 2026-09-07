import requests

BASE = "https://hapi.fhir.org/baseR4"
HEADERS = {"Accept": "application/fhir+json"}

def get(path, **params):
    r = requests.get(f"{BASE}/{path}", params=params, headers=HEADERS)
    r.raise_for_status()  # lanza excepción si status code != 200
    return r.json()

# 1) traer un Encounter que tenga subject (paciente)
bundle = get("Encounter", _count=5)
encounters = [e["resource"] for e in bundle.get("entry", [])]

# Elegimos el primero que traiga referencia de Patient
enc = next((e for e in encounters
            if e.get("subject", {}).get("reference", "").startswith("Patient/")), None)

if enc is None:
    raise SystemExit("No se encontró ningún Encounter con subject de tipo Patient")

print("Encounter id:", enc["id"])
print("status:", enc.get("status"))
print("class code: ", enc.get("class", {}).get("code"))

ref = enc["subject"]["reference"]  # ej: "Patient/12345
print("subject reference:", ref)
print("subject display:", enc["subject"].get("display", "(sin display)"))

#2) Resolver la referencia: separar "Patient/12345" -> read de ese patient
tipo, pid = ref.split("/")
paciente = get(f"{tipo}/{pid}")

nombre = paciente.get("name", [{}])[0]
print("\n--- Paciente resuelto (2° request) ---")
print("id     :", paciente["id"])
print("family :", nombre.get("family", "—"))
print("gender :", paciente.get("gender", "—"))

print("\n⚠️  Hicimos 2 requests para 1 encounter. Con 100 → 101 llamadas (problema N+1).")