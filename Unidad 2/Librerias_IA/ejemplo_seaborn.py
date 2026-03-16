import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("datos.csv")

sns.set(style="whitegrid")

#  Promedio por Nombre
plt.figure(figsize=(8,5))
sns.barplot(x="Nombre", y="Promedio", data=df)
plt.title("Promedio por Estudiante")
plt.show()


# Edad y Promedio
plt.figure(figsize=(8,5))
sns.scatterplot(x="Edad", y="Promedio", data=df)
plt.title("Relación entre Edad y Promedio")
plt.show()

plt.figure(figsize=(6,5))
sns.boxplot(y="Promedio", data=df)
plt.title("Distribución de Promedios")
plt.show()