# AI_Project – Sistema de recomendación con GitHub Copilot

Actividad formativa: **GitHub Copilot** (ETVI02 – Unidad 3, Semana 8).

El objetivo es explorar las tendencias emergentes en inteligencia artificial usando
GitHub Copilot como asistente de programación, construyendo un sistema de
recomendación de productos con aprendizaje automático (K-Nearest Neighbors).

---

## Contenido del repositorio

| Archivo | Descripción |
|---|---|
| `recommendation_system.py` | Entrena un modelo KNN, mide su precisión y recomienda la categoría de un producto y productos similares. |
| `generate_products.py` | Genera el dataset sintético `products.csv` (200 productos, 4 categorías). |
| `products.csv` | Dataset de productos: `feature1` (precio relativo), `feature2` (actividad física), `feature3` (componente tecnológico/intelectual) y `label` (categoría). |
| `requirements.txt` | Dependencias de Python. |
| `capturas/` | Capturas de pantalla del proceso. |

---

## Proceso seguido

### 1. Crear la cuenta en GitHub
Ingresé a <https://github.com/>, fui a **Pricing** y elegí el plan **Free**. Registré mi
correo electrónico, lo validé y entré a mi cuenta.

![Registro en GitHub](capturas/01_registro.png)

### 2. Activar GitHub Copilot
Desde la configuración de la cuenta activé **GitHub Copilot Free** (o el beneficio de
estudiante de GitHub Education) e instalé la extensión **GitHub Copilot** en Visual Studio Code.

![Copilot activado](capturas/02_copilot.png)

### 3. Crear el repositorio
En el Dashboard hice clic en **New**, le di el nombre `AI_Project`, elegí la visibilidad
y agregué un archivo README. Finalmente hice clic en **Create repository**.

![Nuevo repositorio](capturas/03_repositorio.png)

### 4. Clonar el repositorio en Visual Studio Code
En el terminal integrado de VS Code:

```bash
git clone https://github.com/tu_usuario/AI_Project.git
cd AI_Project
```

![Clonar repositorio](capturas/04_clonar.png)

### 5. Generar el código con GitHub Copilot
Creé el archivo `recommendation_system.py` y escribí comentarios describiendo cada paso
(importar librerías, cargar datos, preprocesar, dividir datos, entrenar, evaluar y
recomendar). Copilot fue sugiriendo el código de cada bloque y acepté las sugerencias con
`Tab`, ajustándolas cuando fue necesario. Luego le pedí en el chat de Copilot una función
extra para listar productos similares y un script que generara el dataset de ejemplo.

![Copilot sugiriendo código](capturas/05_copilot_codigo.png)

### 6. Ejecutar el programa

```bash
pip install -r requirements.txt
python generate_products.py
python recommendation_system.py
```

Resultado obtenido:

```
Accuracy: 90.00%
Recommended Product: Hogar

Productos similares en el catálogo:
     feature1  feature2  feature3  label
138      1.58      4.84      3.13  Hogar
6        1.54      4.95      3.60  Hogar
49       2.84      4.35      3.71  Hogar
```

![Ejecución](capturas/06_ejecucion.png)

### 7. Commit y Push a GitHub

```bash
git add .
git commit -m "Add recommendation system example"
git remote add origin https://github.com/tu_usuario/AI_Project.git   # si el repo no fue clonado
git push -u origin main
```

![Push](capturas/07_push.png)

---

## ¿Cómo funciona el modelo?

1. **Datos:** cada producto se describe con tres características numéricas y una categoría
   (Electrónica, Hogar, Deportes o Libros).
2. **Entrenamiento:** se usa el 80 % de los datos para entrenar un clasificador
   `KNeighborsClassifier` con `k = 5` y el 20 % restante para evaluarlo.
3. **Recomendación:** dado un producto nuevo, el modelo busca los 5 productos más cercanos
   y recomienda la categoría mayoritaria; `similar_products()` devuelve los productos más
   parecidos del catálogo.

## Reflexión: Copilot y las tendencias emergentes en IA

GitHub Copilot es un ejemplo de **IA generativa aplicada al desarrollo de software**: un
modelo de lenguaje entrenado con código que sugiere funciones completas a partir de
comentarios en lenguaje natural. En esta actividad permitió escribir el sistema en pocos
minutos, aunque fue necesario **revisar y corregir** sus sugerencias (por ejemplo, el
dataset `products.csv` no existía y hubo que generarlo). La IA acelera el trabajo, pero el
criterio del programador sigue siendo indispensable.

## Referencias

- GitHub. (s. f.). *GitHub Copilot Documentation*. <https://docs.github.com/en/copilot>
- GitHub. (s. f.). *Getting Started with GitHub Copilot*. <https://docs.github.com/en/copilot/getting-started-with-github-copilot>
