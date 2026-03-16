import tensorflow as tf

# Datos de entrenamiento
x_train = tf.constant([0.0, 1.0, 2.0, 3.0, 4.0], dtype=tf.float32)
y_train = tf.constant([2.0, 5.0, 8.0, 11.0, 14.0], dtype=tf.float32)  # y = 3x + 2

# Variables a aprender: peso y sesgo
W = tf.Variable(0.0)  
b = tf.Variable(0.0)


def model(x):
    return W * x + b

def loss(y_true, y_pred):
    return tf.reduce_mean(tf.square(y_true - y_pred))

optimizer = tf.optimizers.SGD(learning_rate=0.01)


for epoch in range(200):
    with tf.GradientTape() as tape:
        y_pred = model(x_train)
        current_loss = loss(y_train, y_pred)
    gradients = tape.gradient(current_loss, [W, b])
    optimizer.apply_gradients(zip(gradients, [W, b]))
    
    if epoch % 20 == 0:
        print(f"Epoch {epoch}: pérdida={current_loss.numpy():.4f}, W={W.numpy():.4f}, b={b.numpy():.4f}")


x_test = tf.constant([5.0, 6.0], dtype=tf.float32)
y_test = model(x_test)
print("Predicciones:", y_test.numpy())