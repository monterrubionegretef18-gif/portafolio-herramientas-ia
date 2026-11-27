import gradio as gr
import pandas as pd

df_ejemplo = pd.DataFrame({
    "Modelo": ["MobileNet", "ResNet", "CLIP"],
    "Precision": [0.85, 0.91, 0.94]
})

with gr.Blocks(title="Catálogo de 10 Componentes Gradio") as demo:
    gr.Markdown("# Catálogo de 10 Componentes de Gradio")

    with gr.Tab("1. Slider (Entrada)"):
        s = gr.Slider(1, 10, value=3, step=1, label="Top K predicciones")
        s.change(lambda x: f"Valor seleccionado: {x}", s, gr.Markdown())

    with gr.Tab("2. Dropdown (Entrada)"):
        d = gr.Dropdown(["Inglés", "Español", "Francés"], value="Español", label="Idioma de salida")
        d.change(lambda x: f"Idioma elegido: {x}", d, gr.Markdown())

    with gr.Tab("3. Radio (Entrada)"):
        r = gr.Radio(["CPU", "GPU (CUDA)"], value="CPU", label="Dispositivo de inferencia")
        r.change(lambda x: f"Ejecutando en: {x}", r, gr.Markdown())

    with gr.Tab("4. CheckboxGroup (Entrada)"):
        cg = gr.CheckboxGroup(["Detección", "Segmentación", "Clasificación"], label="Tareas activas")
        cg.change(lambda x: f"Tareas: {', '.join(x)}", cg, gr.Markdown())

    with gr.Tab("5. Audio (Entrada/Salida)"):
        gr.Audio(sources=["microphone", "upload"], type="filepath", label="Sube o graba audio")

    with gr.Tab("6. Dataframe (Salida)"):
        gr.Dataframe(value=df_ejemplo, label="Comparativa de métricas")

    with gr.Tab("7. BarPlot (Salida)"):
        gr.BarPlot(df_ejemplo, x="Modelo", y="Precision", title="Precisión por modelo", y_lim=[0, 1])

    with gr.Tab("8. JSON (Salida)"):
        gr.JSON(value={"modelo": "mobilenet_v2", "top_1": "golden_retriever", "score": 0.92}, label="Respuesta API")

    with gr.Tab("9. Chatbot (Entrada/Salida)"):
        gr.Chatbot(value=[{"role": "assistant", "content": "¡Hola! Soy un componente de chat para LLMs."}], label="Historial")

    with gr.Tab("10. Code (Entrada/Salida)"):
        gr.Code(value="import gradio as gr\nprint('Hola Gradio 6')", language="python", label="Fragmento de código")

demo.launch()