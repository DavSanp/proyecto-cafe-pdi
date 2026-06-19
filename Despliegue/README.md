# Despliegue (Hugging Face Spaces)

Esta carpeta contiene el código de la aplicación desplegada en **Hugging Face Spaces**,
que sirve el modelo entrenado a través de una interfaz web interactiva construida con Gradio.

**Space en línea:** https://huggingface.co/spaces/Dperezgo/Defectos_Cafe

---

## Clases que detecta el modelo

El sistema detecta y clasifica los granos en 9 categorías (1 sano + 8 tipos de defecto):

| Clase | Tipo de grano | Descripción |
|---|---|---|
| 🟢 `green` | Grano sano | Grano normal, sin defectos. Es el que NO debe retirarse. |
| ⚫ `black` | Grano negro | Sobrefermentado o caído al suelo; aporta sabores a podrido. |
| 🟤 `broken` | Grano partido | Se rompió durante el despulpado o trillado. |
| 🔴 `foreign` | Material extraño | Piedras, palitos u objetos que no son café. |
| 🟡 `fraghusk` | Fragmento de cáscara | Restos pequeños de pergamino o cáscara. |
| 🟠 `husk` | Cáscara / cisco | Cáscara que no se separó bien del grano. |
| 🟢 `immature` | Grano inmaduro | Cosechado verde, antes de tiempo; genera astringencia. |
| 🐛 `infested` | Grano brocado | Perforado por la broca del café (*Hypothenemus hampei*). |
| 🍋 `sour` | Grano agrio / vinagre | Sobrefermentado; sabor a fermento, suele verse amarillento. |

---

## Archivos

| Archivo | Descripción |
|---|---|
| `app.py` | Aplicación Gradio: carga el modelo, recibe la imagen, ejecuta la detección y muestra los resultados. |
| `requirements.txt` | Dependencias que Hugging Face instala automáticamente al construir el Space. |
| `modelo_cafe.pt` | Modelo YOLO26 entrenado (generado en la carpeta `entrenamiento/`). |

---

## Qué hace la aplicación

La app recibe una imagen de granos de café y devuelve:

1. **La imagen anotada** con una caja alrededor de cada grano, etiquetada con su tipo y la
   confianza de la detección.
2. **Un resumen** con el total de granos detectados, cuántas clases se reconocieron y la
   confianza promedio del modelo.
3. **Una gráfica de barras** con el conteo de granos por tipo de defecto.

Incluye un **control de umbral de confianza** ajustable: detecciones por debajo de ese
umbral se descartan. Un umbral bajo detecta más granos pero con más ruido; uno alto solo
muestra las detecciones más seguras. El valor recomendado es 0.25.

La interfaz tiene dos pestañas: una para detectar y otra con información del proyecto,
posibles aplicaciones, mejoras a futuro y limitaciones.

---

## Cómo funciona el código (`app.py`)

1. **Carga del modelo:** se carga `modelo_cafe.pt` con la librería Ultralytics.
2. **Inferencia:** la función `detectar()` pasa la imagen por el modelo con el umbral elegido.
3. **Anotación:** se dibujan las cajas sobre la imagen con el método `.plot()`.
4. **Conteo y resumen:** se cuentan las detecciones por clase y se calcula la confianza
   promedio.
5. **Interfaz:** Gradio construye la página web con el cargador de imágenes, el slider de
   umbral, los resultados y la gráfica.

---

## Cómo desplegar (reproducir el Space)

1. Crear un Space en https://huggingface.co/new-space con SDK **Gradio**.
2. Subir al Space estos archivos:
   - `app.py`
   - `requirements.txt`
   - `modelo_cafe.pt`
   - (opcional) una carpeta `ejemplos/` con imágenes de muestra para el botón de ejemplos.
3. Hugging Face construye el Space automáticamente (instala las dependencias y ejecuta
   `app.py`). Cuando el estado pasa a *Running*, la app queda disponible en línea.

---

## Nota sobre ExecuTorch

El Space utiliza el modelo en formato `.pt` con la librería Ultralytics, por practicidad y
estabilidad. La exportación a **ExecuTorch** (formato `.pte`, documentada en la carpeta
`entrenamiento/`) demuestra que el modelo también es viable en dispositivos de borde como
celulares o Raspberry Pi, aunque el despliegue web no la utilice directamente.
