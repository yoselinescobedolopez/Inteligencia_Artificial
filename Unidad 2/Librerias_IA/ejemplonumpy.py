import numpy as np

arr = np.array([1, 2, 3, 4, 5])
print("Arreglo 1D:", arr)


print("Suma de todos los elementos:", np.sum(arr))
print("Promedio:", np.mean(arr))
print("Máximo:", np.max(arr))
print("Mínimo:", np.min(arr))

# Crear un arreglo  (matriz)
matriz = np.array([[1, 2], [3, 4]])
print("Matriz 2D:\n", matriz)

# Multiplicación de matrices
matriz2 = np.array([[5, 6], [7, 8]])
producto = np.dot(matriz, matriz2)
print("Producto matricial:\n", producto)