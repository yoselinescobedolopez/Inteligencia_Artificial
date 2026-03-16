contactos = {
    "Alicia": "9632512512",
    "Roberto": "9632274016",
    "Carlos": "9632512511"
}


for nombre, telefono in contactos.items():
    print(f"{nombre}: {telefono}")


buscar = input("\nIngresa el nombre a buscar: ")
if buscar in contactos:
    print(f"Teléfono de {buscar}: {contactos[buscar]}")
else:
    print(f"{buscar} no está en la lista.")