import pandas as pd

df = pd.read_csv("datos.csv")



print("\nInformación general:")
print(df.info())

print("\nEstadísticas de la columna Edad:")
print(df["Edad"].describe())

mayores_25 = df[df["Edad"] > 25]
print("\nPersonas con edad > 25:")
print(mayores_25)


# Guardar el DataFrame modificado en un nuevo CSV
df.to_csv("resultado.csv", index=False)
print("\nArchivo 'resultado.csv' creado con los datos actualizados.")