num1 = int(input("Ingresa el primer número: "))
num2 = int(input("Ingresa el segundo número: "))


suma = num1 + num2


if suma > 10:
    print("La suma es mayor que 10.")
elif suma == 10:
    print("La suma es exactamente 10.")
else:
    print("La suma es menor que 10.")