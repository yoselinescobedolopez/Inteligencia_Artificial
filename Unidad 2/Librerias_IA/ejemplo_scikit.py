import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv("datos_estudiantes.csv")

# Variables
X = df[["horas_estudio"]]
y = df["Promedio"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)


model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)


print("MSE:", mean_squared_error(y_test, y_pred))
print("R²:", r2_score(y_test, y_pred))


plt.scatter(df["horas_estudio"], df["Promedio"], label="Datos reales")
plt.plot(X_test, y_pred, color='red', label="Predicción")
plt.xlabel("Horas de estudio")
plt.ylabel("Promedio")
plt.title("Regresión Lineal: Horas de estudio vs Promedio")
plt.legend()
plt.show()