import nltk
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('punkt_tab')

texto = "Hola mundo, esto es un ejemplo de procesamiento de lenguaje natural."

palabras = word_tokenize(texto.lower())

# muestra solo palabra por palabra
palabras = [p for p in palabras if p.isalpha()]

# Cuenta la frecuencia de cada palabra
frecuencia = nltk.FreqDist(palabras)

print("Palabras tokenizadas:", palabras)
print("Frecuencia de palabras:", frecuencia.most_common())