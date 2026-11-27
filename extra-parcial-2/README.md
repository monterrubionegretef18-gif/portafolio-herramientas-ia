# Actividad Extra Parcial II: Diez componentes de Gradio

- **Video explicativo (2-4 min):** [Ver demostración de los 10 componentes](https://drive.google.com/file/d/1payYjTx_PlyeYA3BikQx7FE09DMlE1UX/view?usp=drive_link)

## Tabla de componentes

| # | Componente | Entrada o salida | Para qué sirve | En qué proyecto de IA lo usarías | Ejemplo de código |
|---|---|---|---|---|---|
| 1 | `gr.Slider` | Entrada | Elegir un número moviendo una barra | Ajustar la temperatura o el `top_k` de un modelo | `gr.Slider(1, 10, value=3, label="Top K")` |
| 2 | `gr.Dropdown` | Entrada | Seleccionar una opción de un menú desplegable | Elegir el idioma destino en un traductor | `gr.Dropdown(["Inglés", "Español"], label="Idioma")` |
| 3 | `gr.Radio` | Entrada | Elegir una única opción visible entre varias | Seleccionar si el modelo corre en CPU o GPU | `gr.Radio(["CPU", "GPU"], label="Hardware")` |
| 4 | `gr.CheckboxGroup` | Entrada | Marcar múltiples opciones a la vez | Activar varios filtros de visión artificial | `gr.CheckboxGroup(["Detección", "Clasificación"])` |
| 5 | `gr.Audio` | Entrada / Salida | Grabar micrófono, subir o reproducir audio | Transcripción de voz a texto con Whisper | `gr.Audio(sources=["microphone", "upload"])` |
| 6 | `gr.Dataframe` | Salida | Mostrar tablas de datos estructurados | Comparar métricas de varios modelos | `gr.Dataframe(value=df_ejemplo)` |
| 7 | `gr.BarPlot` | Salida | Graficar comparaciones con barras | Visualizar probabilidades o precisión por clase | `gr.BarPlot(df, x="Modelo", y="Precision")` |
| 8 | `gr.JSON` | Salida | Mostrar estructuras de datos clave-valor | Inspeccionar la respuesta cruda de una API | `gr.JSON(value={"score": 0.92})` |
| 9 | `gr.Chatbot` | Entrada / Salida | Mostrar historial de mensajes conversacionales | Interfaz de un asistente con un LLM | `gr.Chatbot(label="Historial")` |
| 10 | `gr.Code` | Entrada / Salida | Mostrar o editar código con resaltado de sintaxis | Asistente generador de scripts en Python | `gr.Code(language="python")` |
