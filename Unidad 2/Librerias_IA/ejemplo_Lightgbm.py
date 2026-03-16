import pandas as pd
from lightgbm import LGBMClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix
import matplotlib.pyplot as plt

# Cargar CSV
df = pd.read_csv("estudiantes.csv")

X = df[['horas_estudio', 'asistencia', 'tareas_entregadas', 'participa']]
y = df['aprueba']

# Dividir en entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

model = LGBMClassifier(
    boosting_type='gbdt',
    objective='binary',
    n_estimators=100,
    learning_rate=0.1
)

# Entrenar modelo
model.fit(X_train, y_train) 

# Predecir sobre prueba
y_pred = model.predict(X_test)

# Evaluar
accuracy = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

print(f'Precisión: {accuracy:.2f}')
print("Matriz de confusión:")
print(cm)

importances = model.feature_importances_
features = X.columns
plt.barh(features, importances)
plt.title("Importancia de cada feature")
plt.show()

# Predicción de un nuevo estudiante
nuevo_estudiante = pd.DataFrame({
    'horas_estudio': [7],
    'asistencia': [90],
    'tareas_entregadas': [8],
    'participa': [1]
})

prob = model.predict_proba(nuevo_estudiante)[0][1]
print(f'Probabilidad de aprobar: {prob:.2f}')
print(f'Predicción final: {"Aprueba" if prob > 0.5 else "No aprueba"}')