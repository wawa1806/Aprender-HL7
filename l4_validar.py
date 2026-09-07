from fhir.resources.patient import Patient

# Caso 1: un Patient válido
crudo_ok = {
    "resourceType": "Patient",
    "id": "example-cl-001",
    "identifier": [
        {"system": "https://fhir.minsal.cl/CodeSystem/run","value": "15234567-8"}
    ],
    "name": [{"use": "official", "family": "González Rojas", "given": ["María", "Ignacia"]}],
    "gender": "female",
    "birthDate": "1990-03-14",
}

p = Patient(**crudo_ok) #Validación
print("Válido. Acceso por atributo")
print("  family:", p.name[0].family)
print("  given:", p.name[0].given)
print("  gender:", p.gender)
print("  nació:", p.birthDate)

# Caso 2: birthDate mal formado -> debe FALLAR
crudo_malo = {**crudo_ok, "birthDate": "14-03-1990"}  # formato inválido
try:
    Patient(**crudo_malo)
    print("\n✗ No debería llegar aquí")
except Exception as e:
    print("\n✓ Rechazado como se esperaba (birthDate inválido):")
    print("  ", str(e).splitlines()[0])

# Caso 3: gender con un valor que no existe en FHIR -> debe FALLAR 
crudo_genero = {**crudo_ok, "gender": "femenino"}  # FHIR espera male/female/other/unknown
try:
    Patient(**crudo_genero)
    print("\n✗ No debería llegar aquí")
except Exception as e:
    print("\n✓ Rechazado como se esperaba (gender fuera del value set):")
    print("  ", str(e).splitlines()[0])