import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt
import numpy as np

# horas_estudio y asistencia_en_porcentaje
X = [
    [1, 50],
    [2, 60],
    [3, 70],
    [4, 80],
    [5, 90],
    [6, 95],
    [1, 30],
    [2, 40]
]

# 0 = reprueba, 1 = aprueba
y = [0, 0, 1, 1, 1, 1, 0, 0]


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

# Crear modelo XGBoost
model = xgb.XGBClassifier(use_label_encoder=False, eval_metric='logloss')
model.fit(X_train, y_train)


y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))

# Visualización
X_array = np.array(X)
y_array = np.array(y)

plt.figure(figsize=(8,6))

plt.scatter(X_array[:,0], X_array[:,1], c=y_array, cmap='RdBu_r', s=100, edgecolors='k')
plt.xlabel("Horas de estudio")
plt.ylabel("Asistencia (%)")
plt.title("Estudiantes: Aprueba (1) vs Reprueba (0)")


xx, yy = np.meshgrid(np.linspace(0,7,100), np.linspace(20,100,100))
Z = model.predict(np.c_[xx.ravel(), yy.ravel()])
Z = Z.reshape(xx.shape)
plt.contourf(xx, yy, Z, alpha=0.2, cmap='RdBu_r')

plt.show()