import requests

BASE = "https://hapi.fhir.org/baseR4"
HEADERS = {"Accept": "application/fhir+json"}

def get(path, **params):
    r = requests.get(f"{BASE}/{path}", params=params, headers=HEADERS)
    r.raise_for_status()
    return r.json()

def resolver_referencia(ref):
    """Resuelve 'Patient/123'. Devuelve el resource, o None si está roto (404/410)."""
    tipo, pid = ref.split("/")
    r = requests.get(f"{BASE}/{tipo}/{pid}", headers=HEADERS)
    if r.status_code == 200:
        return r.json()
    if r.status_code in (404, 410):
        estado = "borrado (410)" if r.status_code == 410 else "inexistente (404)"
        print(f"⚠️  Referencia colgada {ref}: {estado}. Se omite y se continúa.")
        return None
    r.raise_for_status()   # cualquier otro error sí lo dejamos explotar

# --- Recorremos VARIOS encounters y resolvemos, tolerando referencias rotas ---
bundle = get("Encounter", _count=10)
encounters = [e["resource"] for e in bundle.get("entry", [])]

resueltos, rotos = 0, 0
for enc in encounters:
    ref = enc.get("subject", {}).get("reference", "")
    if not ref.startswith("Patient/"):
        continue
    paciente = resolver_referencia(ref)
    if paciente is None:
        rotos += 1
        continue
    resueltos += 1
    nombre = paciente.get("name", [{}])[0]
    print(f"✓ Encounter {enc['id']} → Patient {paciente['id']} "
          f"({nombre.get('family', '—')})")

print(f"\nResumen: {resueltos} resueltos, {rotos} con referencia rota.")