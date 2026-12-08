# recommendation_system.py
# Sistema de recomendación simple basado en K-Nearest Neighbors (KNN),
# generado con ayuda de GitHub Copilot como parte de la actividad formativa.

# Importar las librerías necesarias
import os

import pandas as pd
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

from generate_products import generar_dataset

# Cargar los datos (ejemplo: dataset de productos)
# Si el dataset no existe, se genera automáticamente
if not os.path.exists("products.csv"):
    generar_dataset().to_csv("products.csv", index=False)
data = pd.read_csv("products.csv")

# Preprocesamiento de datos
# Seleccionar las características y la etiqueta
features = data[["feature1", "feature2", "feature3"]]
labels = data["label"]

# Dividir los datos en conjuntos de entrenamiento y prueba
X_train, X_test, y_train, y_test = train_test_split(
    features, labels, test_size=0.2, random_state=42
)

# Crear y entrenar el modelo
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)

# Realizar predicciones
y_pred = model.predict(X_test)

# Evaluar el modelo
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy * 100:.2f}%")


# Función de recomendación: predice la categoría de un producto
def recommend(product_features):
    sample = pd.DataFrame([product_features], columns=features.columns)
    return model.predict(sample)[0]


# Función adicional: devuelve los productos más parecidos del catálogo
def similar_products(product_features, k=3):
    sample = pd.DataFrame([product_features], columns=features.columns)
    _, indices = model.kneighbors(sample, n_neighbors=k)
    return X_train.iloc[indices[0]].assign(label=y_train.iloc[indices[0]].values)


# Ejemplo de uso de la función de recomendación
if __name__ == "__main__":
    example_product = [1.0, 2.0, 3.0]
    recommended_product = recommend(example_product)
    print(f"Recommended Product: {recommended_product}")
    print("\nProductos similares en el catálogo:")
    print(similar_products(example_product).to_string())
