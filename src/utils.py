from pathlib import Path

def list_downloads(folder: Path):
    return sorted(folder.glob("*.mp3"))