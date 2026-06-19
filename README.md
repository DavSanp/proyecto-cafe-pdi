# ☕ Detección de Defectos en Granos de Café con YOLO26

**Universidad Nacional de Colombia — Sede Manizales**
Facultad de Ingeniería y Arquitectura
Departamento de Ingeniería Eléctrica, Electrónica y Computación
Procesamiento Digital de Imágenes

Profesor: Lucas Iturriago
Monitora: Isabella Valero Mora — lvalerom@unal.edu.co

**Autores:** David Santiago Perez Gomez · Liseth Carolina Yela Medicis

---

## 1. Descripción del problema

En Colombia, la selección de granos de café defectuosos se realiza manualmente: es un
proceso lento, subjetivo y costoso que impacta la calidad y el precio del producto. Este
proyecto automatiza esa tarea mediante **detección de objetos**, identificando y
clasificando cada grano en una de 9 categorías (1 sano + 8 tipos de defecto), ofreciendo
una herramienta de control de calidad objetiva y repetible.

**Tarea de visión por computador:** Detección de objetos (object detection).

---

## 2. Base de datos

- **Nombre:** Coffee Bean Defect (smvw1)
- **Fuente:** Roboflow Universe
- **Enlace:** https://universe.roboflow.com/niacubilla/coffee-bean-defect-smvw1
- **Tamaño:** 2.520 imágenes
- **Clases (9):** black, broken, foreign, fraghusk, green, husk, immature, infested, sour
- **División:** 70% entrenamiento / 20% validación / 10% prueba
- **Preprocesamiento:** Auto-Orient + Resize a 640×640
- **Licencia:** CC BY 4.0

---

## 3. Modelo y arquitectura

- **Modelo:** YOLO26s (Ultralytics)
- **Arquitectura:** detección de objetos basada en CNN, diseño nativamente **NMS-free**
- **Estrategia:** transfer learning desde pesos preentrenados
- **Función de pérdida:** combinación de pérdida de localización (caja), clasificación
  y DFL (Distribution Focal Loss), estándar en YOLO para detección.
- **Métricas:** mAP@50, mAP@50-95, Precision y Recall.

### Hiperparámetros
| Parámetro | Valor |
|---|---|
| Épocas | 50 |
| Image size | 640 |
| Batch | 16 |
| Patience | 15 |

---

## 4. Resultados (conjunto de TEST)

| Métrica | Valor |
|---|---|
| mAP@50 | 97.74% |
| mAP@50-95 | 78.45% |
| Precision | 95.46% |
| Recall | 96.45% |
| Velocidad de inferencia | ~11 ms/imagen |

El modelo alcanza un desempeño alto y equilibrado. La clase `sour` (grano agrio) es la de
menor desempeño (recall 73.5%), consistente con su baja representación en el dataset (2.9%).
Las gráficas de entrenamiento y evaluación están en la carpeta [`resultados/`](resultados/).

---

## 5. Despliegue

El modelo está desplegado y funcional en **Hugging Face Spaces**, con una interfaz
interactiva en Gradio donde cualquier usuario puede subir una imagen y obtener las
detecciones, el conteo por tipo de grano y la confianza promedio del modelo.

- **Space:** https://huggingface.co/spaces/Dperezgo/Defectos_Cafe

El código del despliegue está en la carpeta [`despliegue/`](despliegue/).

---

## 6. Exportación a ExecuTorch

El modelo fue exportado al formato **ExecuTorch** (`.pte`, FP32) para demostrar su
viabilidad en dispositivos de borde (edge), como celulares o Raspberry Pi. El proceso
completo de exportación está documentado en el notebook de [`entrenamiento/`](entrenamiento/)
(secciones 16 y 17). El modelo exportado está en [`modelo_executorch/`](modelo_executorch/).

---

## 7. Estructura del repositorio

```
proyecto-cafe-pdi/
├── README.md                       Este archivo
├── entrenamiento/                  Todo lo hecho en Google Colab
│   ├── Proyecto_PDI.ipynb          Notebook completo (EDA, entrenamiento, evaluación, ExecuTorch)
│   └── README.md                   Explicación de la parte de entrenamiento
├── despliegue/                     Todo lo hecho en Hugging Face Spaces
│   ├── app.py                      Aplicación Gradio
│   ├── requirements.txt            Dependencias del Space
│   ├── modelo_cafe.pt              Modelo entrenado
│   └── README.md                   Explicación de la parte de despliegue
└── resultados/                     Gráficas y métricas del entrenamiento
    ├── results.png                 Curvas de pérdida y métricas por época
    ├── confusion_matrix.png        Matriz de confusión (test)
    ├── BoxPR_curve.png             Curva precision-recall
    └── metricas_reporte.txt        Reporte de métricas por clase
```

---

## 8. Cómo reproducir

1. Crear una cuenta en Roboflow y descargar el dataset (ver enlace en la sección 2).
2. Ejecutar el notebook de `entrenamiento/` en Google Colab con GPU.
3. Desplegar el modelo entrenado en Hugging Face Spaces con los archivos de `despliegue/`.

---

## 9. Referencias

1. **Dataset:** N. Acubilla, *Coffee Bean Defect Dataset (smvw1)*, Roboflow Universe.
   https://universe.roboflow.com/niacubilla/coffee-bean-defect-smvw1

2. **Modelo y framework:** Ultralytics, *YOLO Documentation*.
   https://docs.ultralytics.com

3. **Exportación a edge:** PyTorch, *ExecuTorch Documentation*.
   https://pytorch.org/executorch

4. **Interfaz de despliegue:** Gradio, *Gradio Documentation*.
   https://www.gradio.app/docs

5. **Plataforma de despliegue:** Hugging Face, *Spaces Documentation*.
   https://huggingface.co/docs/hub/spaces

6. **Herramienta de anotación y dataset:** Roboflow.
   https://roboflow.com

7. **Material base del curso:** UN-GCPDS, *Procesamiento Digital de Imágenes*,
   Cuadernos de las clases
   https://github.com/UN-GCPDS/ProcesamientoDigitalImagenes

---

## 10. Licencia

El código de este proyecto se publica con fines académicos. El dataset utilizado está bajo
licencia CC BY 4.0 (ver sección 2).
