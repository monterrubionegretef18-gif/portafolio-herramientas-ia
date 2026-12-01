# Actividad Extra Parcial III: Tu app como API (Opción A)

Script cliente en Python (`gradio_client`) que envía un lote de 10 fotografías a la aplicación publicada en Hugging Face Spaces y exporta las predicciones a `resultados.csv`.

## Conexión y ejecución
- **Dirección de conexión:** `https://huggingface.co/spaces/fernmon18/que-hay-en-la-foto`
- **Cómo correrlo:**
  1. Instalar la biblioteca cliente con `pip install gradio_client`.
  2. Colocar las 10 imágenes dentro de la carpeta `fotos/` y ejecutar:
     ```bash
     python cliente.py
     ```

## Captura de «Usar vía API»
![Página Usar vía API](captura_api.png)

## ¿Cuándo conviene usar un modelo como API en lugar de una app con botones?
Conviene usar un modelo como API cuando se necesita automatizar procesos en lote (por ejemplo, clasificar cientos de imágenes almacenadas en una carpeta sin intervención humana) o cuando se desea integrar el modelo dentro de otro sistema existente, como una aplicación móvil, una página web empresarial o una base de datos, donde otro programa consume directamente los datos estructurados sin pasar por una interfaz visual.