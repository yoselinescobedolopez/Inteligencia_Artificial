import torch

texto = "hola inteligencia artificial"

# dividir el texto en palabras
palabras = texto.split()

# cuenta las palabras
conteo = torch.tensor([palabras.count(p) for p in set(palabras)])

print("Palabras únicas:", set(palabras))
print("Conteo:", conteo)