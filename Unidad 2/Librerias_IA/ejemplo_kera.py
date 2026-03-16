import pandas as pd
import numpy as np
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense

# 1️⃣ Datos de ejemplo
comentarios = [
    "Estudio ingeniería en el Tecnológico",
    "Estoy tomando cursos de inteligencia artificial",
    "Vivo en Monterrey y estudio ciencia de datos",
    "Me gusta jugar fútbol los fines de semana",
    "Disfruto leer libros de ciencia ficción",
    "Hoy fui a pasear con mi familia"
]

# Etiquetas: 0=Estudios, 1=Intereses, 2=Vida personal
labels = [0, 0, 0, 1, 1, 2]

# Convertir etiquetas a one-hot (necesario para categorías múltiples)
labels_one_hot = np.zeros((len(labels), 3))
for i, label in enumerate(labels):
    labels_one_hot[i, label] = 1

# 2️⃣ Tokenización
tokenizer = Tokenizer(num_words=1000, oov_token="<OOV>")
tokenizer.fit_on_texts(comentarios)
sequences = tokenizer.texts_to_sequences(comentarios)
padded_sequences = pad_sequences(sequences, padding='post', maxlen=10)

# 3️⃣ Modelo simple LSTM para clasificación múltiple
model = Sequential([
    Embedding(input_dim=1000, output_dim=16, input_length=10),
    LSTM(32),
    Dense(3, activation='softmax')  # 3 categorías
])

model.compile(loss='categorical_crossentropy', optimizer='adam', metrics=['accuracy'])

# 4️⃣ Entrenamiento
model.fit(padded_sequences, labels_one_hot, epochs=100, verbose=2)

# 5️⃣ Predicción de nuevos comentarios
nuevos_comentarios = [
    "Me encanta programar en Python",
    "Fui a correr por el parque",
    "Hoy estudio matemáticas avanzadas"
]

sequences_nuevos = tokenizer.texts_to_sequences(nuevos_comentarios)
padded_nuevos = pad_sequences(sequences_nuevos, padding='post', maxlen=10)
predicciones = model.predict(padded_nuevos)

categorias = ["Estudios", "Intereses", "Vida personal"]

for comentario, pred in zip(nuevos_comentarios, predicciones):
    categoria = categorias[np.argmax(pred)]
    confianza = np.max(pred)
    print(f"Comentario: {comentario}")
    print(f"Categoría: {categoria} ({confianza:.2f})\n")