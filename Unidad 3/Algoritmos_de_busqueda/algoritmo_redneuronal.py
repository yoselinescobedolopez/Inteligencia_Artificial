import numpy as np

# Datos: ingreso, edad, ahorros, precio_casa
X = np.array([
    [2000, 25, 5000, 150000],
    [3000, 30, 10000, 120000],
    [4000, 35, 20000, 100000],
    [2500, 28, 7000, 130000],
    [5000, 40, 30000, 90000],
    [1500, 22, 2000, 140000],
    [4500, 38, 25000, 95000],
    [3500, 33, 15000, 110000]
])

# 1 = compra, 0 = no compra
y = np.array([[0], [0], [1], [0], [1], [0], [1], [1]])


X_max = np.max(X, axis=0)
X = X / X_max

np.random.seed(1)
weights_input_hidden = np.random.rand(4, 5)
weights_hidden_output = np.random.rand(5, 1)

learning_rate = 0.1


def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def sigmoid_derivative(x):
    return x * (1 - x)

# Entrenamiento
for epoch in range(10000):
    
    hidden_layer = sigmoid(np.dot(X, weights_input_hidden))
    output_layer = sigmoid(np.dot(hidden_layer, weights_hidden_output))
    
    error = y - output_layer
    
  
    d_output = error * sigmoid_derivative(output_layer)
    error_hidden = d_output.dot(weights_hidden_output.T)
    d_hidden = error_hidden * sigmoid_derivative(hidden_layer)
    
    
    weights_hidden_output += hidden_layer.T.dot(d_output) * learning_rate
    weights_input_hidden += X.T.dot(d_hidden) * learning_rate

# Nuevo dato
nuevo = np.array([[3200, 29, 12000, 115000]])
nuevo = nuevo / X_max  

hidden = sigmoid(np.dot(nuevo, weights_input_hidden))
resultado = sigmoid(np.dot(hidden, weights_hidden_output))

print("Probabilidad de comprar casa:", resultado[0][0])