import yt_dlp
import os

def descargar_audio(url):
    """Descarga el mejor audio disponible de YouTube en su formato original."""
    carpeta = "descarga"
    os.makedirs(carpeta, exist_ok=True)  # Crea la carpeta si no existe

    opciones = {
        'format': 'bestaudio/best',
        'outtmpl': f'{carpeta}/%(title)s.%(ext)s',
        # Se elimina 'postprocessors' para no convertir a mp3
    }

    with yt_dlp.YoutubeDL(opciones) as ydl:
        info = ydl.extract_info(url, download=True)
        nombre_archivo = ydl.prepare_filename(info)
        print(f"✅ Descargado: {nombre_archivo}")
        return nombre_archivo

# Ejemplo de uso
if __name__ == "__main__":
    print("🎵 Bot Musical - Descargar audio de YouTube")
    url = input("Pega la URL del video: ")
    descargar_audio(url)