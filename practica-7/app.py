from pathlib import Path
import time
import gradio as gr
import torch
from transformers import pipeline

# Determinar el dispositivo (GPU si está disponible, de lo contrario CPU)
device = 0 if torch.cuda.is_available() else -1

# Inicializar el pipeline de clasificación de imágenes con el modelo especificado
clasificador_pipeline = pipeline(
    task="image-classification",
    model="google/mobilenet_v2_1.0_224",
    device=device
)

def clasificar(imagen):
    if imagen is None:
        return "Por favor, sube o selecciona una imagen.", "0.00 s"
    
    # Medir el tiempo de inferencia del modelo
    inicio = time.perf_counter()
    resultados = clasificador_pipeline(imagen, top_k=3)
    tiempo_total = time.perf_counter() - inicio
    
    # Formatear la salida con la etiqueta y su porcentaje
    salida = []
    for res in resultados:
        etiqueta = res["label"]
        porcentaje = res["score"] * 100
        salida.append(f"{etiqueta}: {porcentaje:.2f}%")
        
    return "\n".join(salida), f"{tiempo_total:.2f} s"

# Cargar automáticamente las imágenes desde la carpeta ejemplos/
carpeta_ejemplos = Path("ejemplos")
extensiones_validas = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}
ejemplos = (
    [
        [str(ruta)]
        for ruta in sorted(carpeta_ejemplos.iterdir())
        if ruta.is_file() and ruta.suffix.lower() in extensiones_validas
    ]
    if carpeta_ejemplos.exists() and carpeta_ejemplos.is_dir()
    else []
)

# Configurar la interfaz de Gradio
interfaz = gr.Interface(
    fn=clasificar,
    inputs=gr.Image(type="pil", label="Sube una imagen"),
    outputs=[
        gr.Textbox(label="Top 3 Predicciones"),
        gr.Textbox(label="Tiempo de inferencia")
    ],
    examples=ejemplos if ejemplos else None,
    title="¿Qué hay en la foto?",
    description="Usa el modelo google/mobilenet_v2_1.0_224."
)

if __name__ == "__main__":
    interfaz.launch()