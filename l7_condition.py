import requests

BASE = "https://hapi.fhir.org/baseR4"
HEADERS = {"Accept": "application/fhir+json"}

def get(path, **params):
    r = requests.get(f"{BASE}/{path}", params=params, headers=HEADERS)
    r.raise_for_status()  # lanza excepción si status code != 200
    return r.json()

def extraer_codigo(codeable, system_preferido=None):
    """De un CodeableConcept saca (system, code, display).
    Si se indica system_preferido, prioriza ese catálogo."""
    if not codeable:
        return (None, None, codeable.get("text") if codeable else None)
    codings = codeable.get("coding", [])
    if system_preferido:
        for c in codings:
            if c.get("system") == system_preferido:
                return (c.get("system"), c.get("code"), c.get("display"))
    #si no, el primer coding disponible
    if codings:
        c = codings[0]
        return (c.get("system"), c.get("code"), c.get("display"))
    # sin codings: al menos devolver el text libre
    return (None, None, codeable.get("text"))

# Traer varios Condition y aplanar código
bundle = get("Condition", _count=10)
condiciones = [e["resource"] for e in bundle.get("entry", [])]

print(f"{'id':<10} {'code':<30} system / display")

print("-" * 70)
for cond in condiciones:
    system, code, display = extraer_codigo(cond.get("code", {}))
    # acortamos el system para que quepa
    sys_corto = (system or "—").split("/")[-1]
    print(f"{cond['id']:>10}  {str(code):>10}  {sys_corto} / {display or cond.get('code',{}).get('text','—')}")