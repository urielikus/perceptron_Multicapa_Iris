import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import warnings

# Suprimir warnings de protobuf durante el desarrollo
warnings.filterwarnings('ignore', category=UserWarning, module='google.protobuf.runtime_version')

print(f"TensorFlow version: {tf.__version__}")
print(f"Keras version: {keras.__version__}")

# Cargar dataset
data = load_iris()  # Contiene 150 muestras de flores con 4 características
X, y = data.data, data.target

print(f"Dataset shape: {X.shape}")
print(f"Classes: {data.target_names}")

# Escalar datos para que cada característica tenga media 0 y varianza 1
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Dividir datos en entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

print(f"Training set: {X_train.shape}")
print(f"Test set: {X_test.shape}")

# Crear la red neuronal (MÉTODO RECOMENDADO)
model = keras.Sequential([
    keras.Input(shape=(4,)),                                # Input layer explícito
    layers.Dense(64, activation='relu'),                    # Capa oculta con 64 neuronas
    layers.Dropout(0.3),                                    # Dropout para evitar sobreajuste
    layers.Dense(32, activation='relu'),                    # Segunda capa oculta
    layers.Dense(3, activation='softmax')                   # Salida con 3 clases
])

# Mostrar arquitectura del modelo
model.summary()

# Compilar modelo: 'adam' ajusta pesos, entropía cruzada mide el error
model.compile(
    optimizer='adam', 
    loss='sparse_categorical_crossentropy', 
    metrics=['accuracy']
)

# Entrenar la red
print("\nIniciando entrenamiento...")
history = model.fit(
    X_train, y_train, 
    epochs=100, 
    batch_size=16, 
    validation_split=0.2, 
    verbose=1
)

# Evaluar en datos nuevos
print("\nEvaluando modelo...")
test_loss, test_acc = model.evaluate(X_test, y_test, verbose=0)
print(f'Precisión en test: {test_acc:.4f}')
print(f'Loss en test: {test_loss:.4f}')

# Hacer predicciones de ejemplo
import numpy as np
predictions = model.predict(X_test[:5], verbose=0)
predicted_classes = np.argmax(predictions, axis=1)

print("\nEjemplos de predicciones:")
for i in range(5):
    true_class = data.target_names[y_test[i]]
    pred_class = data.target_names[predicted_classes[i]]
    confidence = predictions[i][predicted_classes[i]]
    print(f"Muestra {i+1}: Real={true_class}, Predicho={pred_class}, Confianza={confidence:.3f}")