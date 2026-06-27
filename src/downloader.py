import os
import tempfile
from pathlib import Path

from yt_dlp import YoutubeDL
# from youtube_dl import YoutubeDL


def _get_ffmpeg_location() -> str | None:
    return os.environ.get("FFMPEG_LOCATION") or os.environ.get("FFMPEG_PATH")


def _get_cookies_file() -> str | None:
    for env_name in ("YOUTUBE_COOKIES_FILE", "COOKIES_FILE"):
        path = os.environ.get(env_name)
        if path and os.path.exists(path):
            return path

    for env_name in ("YOUTUBE_COOKIES_CONTENT", "COOKIES_CONTENT"):
        content = os.environ.get(env_name)
        if content:
            tmp_path = Path(tempfile.gettempdir()) / "yt_song_cookies.txt"
            tmp_path.write_text(content, encoding="utf-8")
            return str(tmp_path)

    for candidate in (
        Path(__file__).resolve().parent.parent / "cookies.txt",
        Path.cwd() / "cookies.txt",
    ):
        if candidate.exists():
            return str(candidate)

    return None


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

    cookies_file = _get_cookies_file()
    if cookies_file:
        options["cookiefile"] = cookies_file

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
            if "sign in to confirm you’re not a bot" in message.lower() or "sign in to confirm you're not a bot" in message.lower():
                raise RuntimeError(
                    "YouTube blocked the request. Add a valid cookies.txt file or set YOUTUBE_COOKIES_CONTENT in the deployment environment."
                ) from exc
            raise