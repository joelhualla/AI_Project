# generate_products.py
# Genera un dataset sintético de productos (products.csv) para el sistema de recomendación.
# Cada producto tiene tres características numéricas y una etiqueta de categoría.

import numpy as np
import pandas as pd

CATEGORIAS = {
    "Electronica": (8.0, 2.0, 7.0),
    "Hogar":       (3.0, 6.0, 4.0),
    "Deportes":    (5.0, 8.0, 2.0),
    "Libros":      (1.0, 2.0, 9.0),
}


def generar_dataset(n_por_categoria: int = 50, semilla: int = 42) -> pd.DataFrame:
    rng = np.random.default_rng(semilla)
    filas = []
    for categoria, centro in CATEGORIAS.items():
        puntos = rng.normal(loc=centro, scale=1.2, size=(n_por_categoria, 3))
        for f1, f2, f3 in puntos:
            filas.append({
                "feature1": round(f1, 2),  # precio relativo
                "feature2": round(f2, 2),  # nivel de actividad física
                "feature3": round(f3, 2),  # componente tecnológico / intelectual
                "label": categoria,
            })
    return pd.DataFrame(filas).sample(frac=1, random_state=semilla).reset_index(drop=True)


if __name__ == "__main__":
    df = generar_dataset()
    df.to_csv("products.csv", index=False)
    print(f"products.csv generado con {len(df)} productos.")
