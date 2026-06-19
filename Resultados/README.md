# Resultados

Esta carpeta reúne las gráficas y métricas obtenidas durante el entrenamiento y la
evaluación del modelo YOLO26 para la detección de defectos en granos de café.

---

## 1. Curvas de entrenamiento

La siguiente figura muestra la evolución del modelo a lo largo de las 50 épocas. En la
fila superior se observan las **pérdidas de entrenamiento** (box_loss, cls_loss, dfl_loss)
y en la inferior las **métricas de validación** (precision, recall, mAP@50, mAP@50-95).

![Curvas de entrenamiento](results.png)

**Interpretación:** las pérdidas disminuyen de forma sostenida mientras las métricas suben
y se estabilizan, lo que indica un entrenamiento sano, sin sobreajuste evidente. La
disminución conjunta de las pérdidas de localización (box) y de clasificación (cls)
confirma que el modelo aprende tanto a ubicar los granos como a identificar su tipo.

---

## 2. Matriz de confusión (test)

La matriz de confusión normalizada muestra, para cada clase real, qué proporción fue
clasificada correctamente (diagonal) y con qué clases se confunde (fuera de la diagonal).

![Matriz de confusión](confusion_matrix.png)

**Interpretación:** la diagonal concentra los valores altos, lo que refleja un buen
desempeño general. Las confusiones se dan principalmente entre clases visualmente
parecidas y en la clase `sour`, que es la de menor representación en el dataset.

---

## 3. Curva Precision-Recall

La curva precision-recall resume el equilibrio entre precisión y exhaustividad del modelo
para cada clase y en promedio (mAP@50).

![Curva Precision-Recall](BoxPR_curve.png)

**Interpretación:** un área grande bajo la curva indica que el modelo mantiene alta
precisión incluso al aumentar el recall. La curva promedio confirma el mAP@50 de 97.7%.

---

## 4. Reporte de métricas

El archivo [`metricas_reporte.txt`](metricas_reporte.txt) contiene las métricas globales y
por clase en el conjunto de test.

### Métricas globales (test)

| Métrica | Valor |
|---|---|
| mAP@50 | 97.74% |
| mAP@50-95 | 78.45% |
| Precision | 95.46% |
| Recall | 96.45% |

### Métricas por clase (test)

| Clase | Precision | Recall | mAP@50 |
|---|---|---|---|
| black | 0.996 | 1.000 | 0.995 |
| broken | 0.952 | 1.000 | 0.995 |
| foreign | 0.977 | 0.992 | 0.995 |
| fraghusk | 0.980 | 1.000 | 0.995 |
| green | 0.970 | 1.000 | 0.992 |
| husk | 0.946 | 0.955 | 0.980 |
| immature | 0.971 | 1.000 | 0.995 |
| infested | 0.984 | 1.000 | 0.995 |
| sour | 0.815 | 0.735 | 0.855 |

**Observación clave:** ocho de las nueve clases superan el 98% de mAP@50. La clase `sour`
(grano agrio) es la de menor desempeño, con un recall de 73.5%. Esto es coherente con el
análisis exploratorio: `sour` es la clase menos representada en el dataset (apenas el 2.9%
de las instancias de entrenamiento), por lo que el modelo dispone de menos ejemplos para
aprenderla. Es la principal área de mejora del proyecto.

---

## Archivos de esta carpeta

| Archivo | Descripción |
|---|---|
| `results.png` | Curvas de pérdida y métricas por época |
| `confusion_matrix.png` | Matriz de confusión normalizada (test) |
| `BoxPR_curve.png` | Curva precision-recall |
| `metricas_reporte.txt` | Reporte completo de métricas por clase |
