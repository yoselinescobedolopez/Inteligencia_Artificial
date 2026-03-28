import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
import matplotlib.pyplot as plt

# Transforma las imagenes a 64x64

transformaciones = transforms.Compose([
    transforms.Resize((64, 64)),  
    transforms.ToTensor(),        
])


# Dataset 
dataset_mascotas = datasets.OxfordIIITPet(
    root="./data",
    split="trainval",
    target_types="binary-category",  
    download=True,
    transform=transformaciones
)

cargador_datos = DataLoader(dataset_mascotas, batch_size=32, shuffle=True)

# Definición de la red neuronal CNN

class RedCNNGatoPerro(nn.Module):
    def __init__(self):
        super().__init__()
        self.capas_convolucionales = nn.Sequential(
            nn.Conv2d(3, 16, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),

            nn.Conv2d(16, 32, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),

            nn.Conv2d(32, 64, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
        )
        self.capas_completamente_conectadas = nn.Sequential(
            nn.Flatten(),
            nn.Linear(64*8*8, 128),
            nn.ReLU(),
            nn.Linear(128, 1),  # Salida binaria: gato o perro
            nn.Sigmoid()
        )

    def forward(self, x):
        x = self.capas_convolucionales(x)
        x = self.capas_completamente_conectadas(x)
        return x

clasificador_mascotas = RedCNNGatoPerro()


funcion_perdida = nn.BCELoss()  
optimizador = optim.Adam(clasificador_mascotas.parameters(), lr=0.001)


# Entrenamiento de la red neuronal
epocas = 5
historial_perdida = []

for epoca in range(epocas):
    perdida_total = 0
    for imagenes_batch, etiquetas_batch in cargador_datos:
        etiquetas_batch = etiquetas_batch.float().unsqueeze(1)  
        salidas = clasificador_mascotas(imagenes_batch)
        perdida = funcion_perdida(salidas, etiquetas_batch)

        optimizador.zero_grad()
        perdida.backward()
        optimizador.step()

        perdida_total += perdida.item()

    perdida_promedio = perdida_total / len(cargador_datos)
    historial_perdida.append(perdida_promedio)
    print(f"Época {epoca+1}, Pérdida promedio: {perdida_promedio:.4f}")

# Grafica la pérdida durante el entrenamiento

plt.plot(historial_perdida, marker='o')
plt.title("Evolución de la pérdida durante el entrenamiento")
plt.xlabel("Época")
plt.ylabel("Pérdida")
plt.show()


# Muestra algunas imágenes y predicciones segun la red
imagenes_muestra, etiquetas_muestra = next(iter(cargador_datos))
salidas_muestra = clasificador_mascotas(imagenes_muestra)
predicciones_binarias = (salidas_muestra > 0.5).int().squeeze(1)  #las sadidas binarias muestran 0 = gato, 1 = perro

plt.figure(figsize=(12, 5))
for i in range(min(10, len(imagenes_muestra))):
    plt.subplot(2, 5, i+1)
    plt.imshow(imagenes_muestra[i].permute(1, 2, 0))  
    plt.title(f"Real: {'Gato' if etiquetas_muestra[i]==0 else 'Perro'}\nPred: {'Gato' if predicciones_binarias[i]==0 else 'Perro'}")
    plt.axis("off")
plt.show()