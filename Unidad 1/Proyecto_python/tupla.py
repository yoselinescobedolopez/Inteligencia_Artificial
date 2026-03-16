estudiantes = ("Alicia", "Roberto", "Carlos", "María")



buscar = input("Ingresa el nombre del estudiante a buscar: ")


if buscar in estudiantes:
    print(f"{buscar} está registrado en la lista.")
    
    print("Se encuentra en la posición:", estudiantes.index(buscar))
else:
    print(f"{buscar} no está en la lista.")