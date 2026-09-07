import requests

BASE = "https://hapi.fhir.org/baseR4"
HEADERS = {"Accept": "application/fhir+json"}

def get(path, **params):
    r = requests.get(f"{BASE}/{path}", params=params, headers=HEADERS)
    r.raise_for_status()
    return r.json()

def extraer_valor(obs):
    """Maneja value[x] polimórfico: devuelve (valor, unidad) como texto legible."""
    if "valueQuantity" in obs:
        q = obs["valueQuantity"]
        return (q.get("value"), q.get("unit", ""))
    if "valueCodeableConcept" in obs:
        cc = obs["valueCodeableConcept"]
        texto = cc.get("text") or (cc.get("coding", [{}])[0].get("display"))
        return (texto, "(codificado)")
    if "valueString" in obs:
        return (obs["valueString"], "(texto)")
    if "valueBoolean" in obs:
        return (obs["valueBoolean"], "(booleano)")
    return (None, "(sin value / componente)")

def codigo_loinc(obs):
    for c in obs.get("code", {}).get("coding", []):
        if c.get("system") == "http://loinc.org":
            return c.get("code"), c.get("display")
    # si no hay LOINC, devuelvo el primer coding o el texto
    codings = obs.get("code", {}).get("coding", [])
    if codings:
        return codings[0].get("code"), codings[0].get("display")
    return None, obs.get("code", {}).get("text")

# Traer observaciones de laboratorio
bundle = get("Observation", category="laboratory", _count=12)
observaciones = [e["resource"] for e in bundle.get("entry", [])]

print(f"{'id':>10} {'LOINC':>10} {'valor':>12} {'unidad':>12} qué se midió")
print("\n")
for obs in observaciones:
    code, display = codigo_loinc(obs)
    valor, unidad = extraer_valor(obs)
    print(f"{obs['id']:>10} {str(code):>10} {str(valor):>12} {str(unidad):>12} "
          f"{(display or '--')[:30]}")