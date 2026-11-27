import csv
from pathlib import Path
from gradio_client import Client, handle_file

# Si prefieres conectarte a tu Space público, cambia esta URL por la de Hugging Face
URL_APP = "http://127.0.0.1:7860"
client = Client(URL_APP)

carpeta_fotos = Path("fotos")
extensiones = {".jpg", ".jpeg", ".png"}
fotos = sorted(p for p in carpeta_fotos.iterdir() if p.suffix.lower() in extensiones)

with open("resultados.csv", mode="w", newline="", encoding="utf-8") as archivo_csv:
    escritor = csv.writer(archivo_csv)
    escritor.writerow(["foto", "etiqueta", "porcentaje", "tiempo"])

    for foto in fotos:
        # Nota: Si en "Usar vía API" aparece "/predict" en lugar de "/clasificar", cámbialo aquí
        resultado_etiquetas, tiempo = client.predict(
            imagen=handle_file(str(foto)),
            api_name="/clasificar"
        )

        mejor = resultado_etiquetas["confidences"][0]
        etiqueta = mejor["label"]
        porcentaje = f"{mejor['confidence'] * 100:.2f}%"

        escritor.writerow([foto.name, etiqueta, porcentaje, tiempo])
        print(f"Procesada: {foto.name} -> {etiqueta} ({porcentaje}) en {tiempo}")

print("Listo. Resultados guardados en resultados.csv")