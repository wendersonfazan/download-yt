from pytubefix import YouTube
from pytubefix.cli import on_progress
from pathlib import Path

url = input("Enter YouTube video URL: ")
modo = input("Deseja baixar apenas o áudio? (s/n): ").strip().lower()

destino = Path.home() / "Downloads"
destino.mkdir(parents=True, exist_ok=True)

yt = YouTube(url, on_progress_callback=on_progress)
print(f"Title: {yt.title}\nDuration: {yt.length} seconds\nViews: {yt.views}")

if modo == "s":
    audio_stream = yt.streams.filter(only_audio=True).first()
    audio_stream.download(output_path=destino, filename=yt.title + ".mp3")
    print(f"Áudio baixado em {destino}")
else:
    yt.streams.get_highest_resolution().download(output_path=destino)
    print(f"Vídeo baixado em {destino}")
