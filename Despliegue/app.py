import time
import gradio as gr
import pandas as pd
from ultralytics import YOLO
from PIL import Image

model = YOLO("modelo_cafe.pt")

DESCRIPCIONES = {
    "black": "Grano negro (sobrefermentado)",
    "broken": "Grano partido",
    "foreign": "Material extraño",
    "fraghusk": "Fragmento de cáscara",
    "green": "Grano sano",
    "husk": "Cáscara / cisco",
    "immature": "Grano inmaduro",
    "infested": "Grano brocado (broca)",
    "sour": "Grano agrio / vinagre",
}

def detectar(imagen, umbral):
    if imagen is None:
        return None, "Sube una imagen primero.", None

    t0 = time.time()
    resultado = model.predict(imagen, conf=umbral, verbose=False)[0]
    ms = (time.time() - t0) * 1000

    img_anotada = Image.fromarray(resultado.plot()[:, :, ::-1])

    # Conteo por clase y confianzas
    conteo = {}
    confianzas = []
    for box in resultado.boxes:
        nombre = model.names[int(box.cls)]
        conteo[nombre] = conteo.get(nombre, 0) + 1
        confianzas.append(float(box.conf))

    if not conteo:
        return img_anotada, "No se detectaron granos con este umbral. Prueba bajándolo.", None

    total = sum(conteo.values())
    conf_prom = 100 * sum(confianzas) / len(confianzas)

    resumen = (
        f"## Resultados del análisis\n\n"
        f"**Total de granos detectados:** {total}\n\n"
        f"**Clases reconocidas:** {len(conteo)} de 9\n\n"
        f"**Confianza promedio del modelo:** {conf_prom:.1f}%\n\n"
        f"⏱️ Procesado en {ms:.0f} ms\n\n"
        f"---\n**Detalle por tipo de grano:**\n"
    )
    for clase, n in sorted(conteo.items(), key=lambda x: -x[1]):
        resumen += f"- {DESCRIPCIONES.get(clase, clase)}: **{n}**\n"

    # Datos para la gráfica
    df = pd.DataFrame(
        [{"Tipo": DESCRIPCIONES.get(k, k), "Cantidad": v}
         for k, v in sorted(conteo.items(), key=lambda x: -x[1])]
    )

    return img_anotada, resumen, df

with gr.Blocks(title="Detección de Defectos en Café") as demo:

    gr.Markdown(
        "# ☕ Detección de Defectos en Granos de Café\n"
        "Sistema de visión por computador modelo YOLO26 que identifica y clasifica "
        "granos de café en 9 categorías (1 sano + 8 tipos de defecto)."
    )

    with gr.Tabs():
        # ---- Pestaña 1: Detección ----
        with gr.TabItem("🔍 Detectar"):
            with gr.Row():
                with gr.Column():
                    entrada = gr.Image(type="pil", label="Foto de granos de café")
                    umbral = gr.Slider(0.05, 0.95, value=0.25, step=0.05,
                                       label="Umbral de confianza")
                    boton = gr.Button("Analizar granos", variant="primary")
                    # Imágenes de ejemplo (sube 2-3 a la carpeta 'ejemplos/' del Space)
                    gr.Examples(
                        examples=[
                            ["IMG_6123.jpg"],
                            ["IMG_5402.jpg"],
                        ],
                        inputs=entrada,
                        label="Imágenes de ejemplo"
                    )
                with gr.Column():
                    salida_img = gr.Image(type="pil", label="Detecciones")
                    salida_txt = gr.Markdown()
                    salida_graf = gr.BarPlot(x="Cantidad", y="Tipo",
                                             title="Granos detectados por tipo",
                                             height=260)

            boton.click(detectar, [entrada, umbral],
                        [salida_img, salida_txt, salida_graf])
            umbral.change(detectar, [entrada, umbral],
                          [salida_img, salida_txt, salida_graf])

        # ---- Pestaña 2: Acerca + Mejoras futuras ----
        with gr.TabItem("📋 Acerca + Mejoras futuras"):
            gr.Markdown(
                "## El problema\n"
                "Colombia siendo uno de los principales productores de café del mundo, la selección de granos defectuosos se hace manualmente: "
                "es un proceso lento y costoso. Este sistema lo automatiza con "
                "visión por computador, ofreciendo una clasificación objetiva y repetible.\n\n"
                "## El modelo\n"
                "- **Arquitectura:** YOLO26 (detección de objetos, NMS-free)\n"
                "- **Clases:** 9 (sano + 8 tipos de defecto)\n"
                "- **Dataset:** 2.520 imágenes (Roboflow)\n"
                "- **Desempeño en test:** mAP@50 = 97.7%, recall = 96.5%\n\n"
                "## Posibles aplicaciones\n"
                "- Apoyo a pequeños caficultores y cooperativas en el control de calidad.\n"
                "- Integración en bandas transportadoras para selección automática.\n"
                "- Herramienta educativa para estandarizar el criterio de selección.\n"
                "- Despliegue en dispositivos de bajo costo (celular, Raspberry Pi) en finca.\n\n"
                "## Mejoras a futuro\n"
                "- **Balanceo de clases:** reforzar las clases poco representadas (ej. grano "
                "agrio) con más ejemplos, para mejorar su detección.\n"
                "- **Cuantificación de calidad:** integrar un sistema de categorías alineado "
                "con la norma oficial del café colombiano.\n"
                "## ⚠️ Limitaciones actuales\n"
                "El modelo fue entrenado con imágenes de **fondo controlado**, por lo que su "
                "desempeño puede disminuir en condiciones de captura muy distintas.\n\n"
                "*Proyecto de Procesamiento Digital de Imágenes — Universidad Nacional de "
                "Colombia, sede Manizales.*"
                "*Profesor: Lucas Miguel Uturriago Salas*"
                "*Monitora: Laura Isabella Valero Mora*"
            )

    demo.launch(theme=gr.themes.Soft(primary_hue="amber"))