# Entrenamiento (Google Colab)

Esta carpeta contiene todo el trabajo realizado en Google Colab: la exploración del
dataset, el entrenamiento del modelo, su evaluación y la exportación a ExecuTorch.

## Archivo

- **`Proyecto_PDI.ipynb`** — Notebook completo. Está organizado en secciones numeradas:

| Sección | Contenido |
|---|---|
| 0 | Instalación de librerías y verificación de GPU |
| 1 | Montaje de Google Drive |
| 2 | Descarga del dataset desde Roboflow |
| 3–5 | Exploración de datos (clases, conteos, desbalance) |
| 6 | Visualización de imágenes con sus cajas |
| 7–8 | Configuración de rutas e hiperparámetros |
| 9 | Entrenamiento de YOLO26 (transfer learning) |
| 10–13 | Evaluación en test, métricas por clase, matriz de confusión, predicciones |
| 14–15 | Guardado de resultados y reporte de métricas |
| 16–17 | Exportación del modelo a ExecuTorch (.pte) |

## Cómo ejecutar

1. Abrir el notebook en Google Colab.
2. Activar GPU: *Entorno de ejecución → Cambiar tipo de entorno → GPU*.
3. Reemplazar `TU_API_KEY` (sección 2) por la API key personal de Roboflow.
4. Ejecutar las celdas en orden.

## Notas

- El dataset se descarga directamente desde Roboflow; no es necesario subir imágenes.
- Los resultados (modelo, gráficas, métricas) se guardan automáticamente en Google Drive.
- El modelo entrenado (`modelo_cafe.pt`) es el que se usa en el despliegue.
