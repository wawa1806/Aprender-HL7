from datetime import date

paciente = {
    "resourceType": "Patient",
    "id": "example-cl-001",
    "identifier": [
        {
            "use": "official",
            "system": "http://fhir.minsal.cl/CodeSystem/run",
            "value": "15234567-8"
        }
    ],
    "name": [
        {
            "use": "official",
            "family": "González Rojas",
            "given": ["María", "Ignacia"]
        }
    ],
    "gender": "female",
    "birthDate": "1990-03-14",
    "address": [{
        "district": "Providencia",
        "state": "Región Metropolitana",
    }]
}

def buscar_rut(recurso):
    "Devuelve el value del identifier cuyo system es el del RUN chileno"
    for ident in recurso.get("identifier", []):
        if "run" in ident.get("system", "").lower():
            return ident.get("value")
    return None

def calcular_edad(fecha_nac):
    n = date.fromisoformat(fecha_nac)
    hoy = date.today()
    return hoy.year - n.year - ((hoy.month, hoy.day) < (n.month, n.day))

def patient_a_fila(p):
    nombre = p["name"][0]
    return {
        "id": p["id"],
        "rut": buscar_rut(p),
        "nombre_completo": f"{' '.join(nombre['given'])} {nombre['family']}",
        "sexo": p.get("gender"),
        "edad": calcular_edad(p["birthDate"]),
        "comuna": p["address"][0].get("district")
    }

fila = patient_a_fila(paciente)
for k,v in fila.items():
    print(f"{k:16}: {v}")