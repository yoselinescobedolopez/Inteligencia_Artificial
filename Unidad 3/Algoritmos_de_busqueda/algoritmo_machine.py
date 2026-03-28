from sklearn.linear_model import LinearRegression
import numpy as np

# se muestran las horas de estudio y la calificacion obtenida
X = np.array([[1], [2], [3], [4], [5]])
y = np.array([6, 6, 8, 9, 9])

modelo = LinearRegression()
modelo.fit(X, y)

# Aqui se predice la calificacion que obtendra
print(modelo.predict([[6]]))