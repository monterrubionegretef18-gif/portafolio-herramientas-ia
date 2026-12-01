import csv
from pathlib import Path
from gradio_client import Client, handle_file

client = Client("fernmon18/que-hay-en-la-foto")

# Ahora sí apunta directo a /fotos donde están tus 10 imágenes
carpeta_fotos = Path("/fotos")
extensiones = {".jpg", ".jpeg", ".png"}
fotos = sorted(p for p in carpeta_fotos.iterdir() if p.suffix.lower() in extensiones)

print(f"Se encontraron {len(fotos)} fotos.")

with open("/content/resultados.csv", mode="w", newline="", encoding="utf-8") as archivo_csv:
    escritor = csv.writer(archivo_csv)
    escritor.writerow(["foto", "etiqueta", "porcentaje", "tiempo"])

    for foto in fotos:
        resultado_etiquetas, tiempo = client.predict(
            imagen=handle_file(str(foto)),
            api_name="/clasificar"
        )
        
        mejor = resultado_etiquetas["confidences"][0]
        etiqueta = mejor["label"]
        porcentaje = f"{mejor['confidence'] * 100:.2f}%"
        
        escritor.writerow([foto.name, etiqueta, porcentaje, tiempo])
        print(f"Procesada: {foto.name} -> {etiqueta} ({porcentaje}) en {tiempo}")

print("¡Listo! Entra a la carpeta 'content' a la izquierda para descargar resultados.csv.")