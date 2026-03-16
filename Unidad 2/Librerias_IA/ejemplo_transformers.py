import pandas as pd
from transformers import pipeline

#  análisis de sentimiento
analizador = pipeline("sentiment-analysis")


df = pd.read_csv("estudiantes_spacy.csv")

# analiza los comentarios
for i, fila in df.iterrows():
    
    comentario = fila["comentario"]
    nombre = fila["nombre"]
    
    resultado = analizador(comentario)
    
    print("Estudiante:", nombre)
    print("Comentario:", comentario)
    print("Sentimiento:", resultado[0]["label"])
    print("Confianza:", resultado[0]["score"])
    print()