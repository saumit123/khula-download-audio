import os
from yt_dlp import YoutubeDL
# from youtube_dl import YoutubeDL
from pathlib import Path


def _get_ffmpeg_location() -> str | None:
    return os.environ.get("FFMPEG_LOCATION") or os.environ.get("FFMPEG_PATH")


def download_audio(url, output_dir: Path):
    options = {
        "format": "bestaudio/best",
        "outtmpl": str(output_dir / "%(title)s.%(ext)s"),
        "noplaylist": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192"
        }]
    }

    ffmpeg_location = _get_ffmpeg_location()
    if ffmpeg_location:
        options["ffmpeg_location"] = ffmpeg_location

    with YoutubeDL(options) as ydl:
        try:
            info = ydl.extract_info(url, download=True)
            return info.get("title", "Unknown")
        except Exception as exc:
            message = str(exc)
            if "ffprobe and ffmpeg not found" in message.lower():
                raise RuntimeError(
                    "ffmpeg and ffprobe are not available. "
                    "Install ffmpeg, add it to PATH, or set FFMPEG_LOCATION."
                ) from exc
            raise