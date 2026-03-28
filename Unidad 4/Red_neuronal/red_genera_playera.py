import tensorflow as tf
from tensorflow.keras import layers, models
import tensorflow_datasets as tfds
import numpy as np
from PIL import Image, ImageDraw
from IPython.display import display

# carga el dataset
dataset, info = tfds.load(
    'oxford_iiit_pet',
    split=['train[:80%]', 'train[80%:]'],
    as_supervised=True,
    with_info=True
)

dataset_entrenamiento, dataset_validacion = dataset
nombres_clases = info.features['label'].names
print("Clases encontradas:", nombres_clases)


def procesar_imagen(imagen, etiqueta):
    imagen = tf.image.resize(imagen, (64, 64))
    imagen = tf.cast(imagen, tf.float32) / 255.0
    return imagen, etiqueta

dataset_entrenamiento = dataset_entrenamiento.map(procesar_imagen).batch(8)
dataset_validacion = dataset_validacion.map(procesar_imagen).batch(8)


# MODELO CNN

modelo = models.Sequential([
    layers.Input(shape=(64, 64, 3)),
    layers.Conv2D(16, (3, 3), activation='relu'),
    layers.MaxPooling2D(),
    layers.Conv2D(32, (3, 3), activation='relu'),
    layers.MaxPooling2D(),
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D(),
    layers.Flatten(),
    layers.Dense(64, activation='relu'),
    layers.Dense(len(nombres_clases), activation='softmax')
])

modelo.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)


# ENTRENAMIENTO

print("\nEntrenando la red neuronal...\n")
modelo.fit(
    dataset_entrenamiento,
    validation_data=dataset_validacion,
    epochs=5
)

# prediccion
def predecir_imagen_tensor(imagen):
    imagen_proc = tf.image.resize(imagen, (64, 64))
    imagen_proc = tf.cast(imagen_proc, tf.float32) / 255.0
    imagen_proc = tf.expand_dims(imagen_proc, axis=0)

    prediccion = modelo.predict(imagen_proc, verbose=0)
    indice = np.argmax(prediccion)
    clase_predicha = nombres_clases[indice]
    confianza = np.max(prediccion) * 100

    print(f"Predicción: {clase_predicha}")
    print(f"Confianza: {confianza:.2f}%")
    return clase_predicha

# 
# DIBUJAR PLAYERA CON PATRON

def dibujar_playera_con_patron(imagen_patron_tensor, titulo="Playera"):
    
    imagen_np = (imagen_patron_tensor.numpy() * 255).astype(np.uint8)
    patron = Image.fromarray(imagen_np).resize((35, 35)).convert("RGBA")

    # Crear lienzo para la playera
    lienzo = Image.new("RGBA", (900, 700), "white")
    draw = ImageDraw.Draw(lienzo)

   
    draw.ellipse((410, 100, 490, 160), fill="white", outline="black")

    # Posiciones del patrón
    posiciones = []
    for y in range(100, 500, 35):
        for x in range(300, 600, 35):
            if (410 <= x <= 490) and (100 <= y <= 160):
                continue
            if y < 250 and (x < 350 or x > 550):
                posiciones.append((x, y))
            elif 350 <= x <= 550:
                posiciones.append((x, y))

    # Pega el  patrón
    for x, y in posiciones:
        lienzo.paste(patron, (x, y), patron)


    display(lienzo)


# Tomar imagen de validación para predecir
for imagen_prediccion, etiqueta in dataset_validacion.take(1):
    resultado = predecir_imagen_tensor(imagen_prediccion[0])

# Tomar  imagen aleatoria de entrenamiento como patrón para playera
for imagen_patron, etiqueta in dataset_entrenamiento.shuffle(1000).take(1):
    dibujar_playera_con_patron(imagen_patron[0], f"Playera con patrón")