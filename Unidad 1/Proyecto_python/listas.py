
numeros = []

cantidad = int(input("¿Cuántos números quieres sumar? "))

for i in range(cantidad):
    num = float(input(f"Ingrese el número {i+1}: "))
    numeros.append(num)

suma = sum(numeros)

print("La suma de los números es:", suma)


conteo = str(suma).count('2')
print("El dígito 2 aparece", conteo, "veces en el resultado")