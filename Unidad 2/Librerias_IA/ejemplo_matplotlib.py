import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("datos.csv")


print("\nInformación general:")
print(df.info())

print("\nEstadísticas de la columna Promedio:")
print(df["Promedio"].describe())

print("\nEstadísticas de la columna Edad:")
print(df["Edad"].describe())


#Promedio por Nombre
plt.figure(figsize=(8,5))
plt.bar(df["Nombre"], df["Promedio"], color="skyblue")
plt.title("Promedio de cada persona")
plt.xlabel("Nombre")
plt.ylabel("Promedio")
plt.show()

#  grafica de edades
plt.figure(figsize=(8,5))
plt.hist(df["Edad"], bins=5, color="lightgreen", edgecolor="black")
plt.title("Distribución de edades")
plt.xlabel("Edad")
plt.ylabel("Cantidad de personas")
plt.show()

