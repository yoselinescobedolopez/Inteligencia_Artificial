from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

# Datos
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([6, 6, 8, 9, 9])

modelo = LinearRegression()
modelo.fit(X, y)

prediccion = modelo.predict([[6]])
print("Predicción para 6 horas:", prediccion[0])


X_line = np.linspace(1, 6, 100).reshape(-1, 1)
y_line = modelo.predict(X_line)

# Gráfica
plt.scatter(X, y, color='blue', label='Datos reales')
plt.plot(X_line, y_line, color='red', label='Línea de regresión')

# Punto predicho
plt.scatter(6, prediccion, color='green', label='Predicción (6 hrs)')


plt.xlabel("Horas de estudio")
plt.ylabel("Calificación")
plt.title("Regresión Lineal: Horas vs Calificación")
plt.legend()

plt.show()