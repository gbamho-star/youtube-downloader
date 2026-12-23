"""YouTube downloader. Run `python youtube_downloader.py`, then paste a link."""
from pathlib import Path

import imageio_ffmpeg
from yt_dlp import YoutubeDL
from yt_dlp.utils import DownloadError

SAVE_TO = Path(__file__).resolve().parent / "downloads"


def download(url, audio_only):
    options = {
        "outtmpl": str(SAVE_TO / "%(title).150B [%(id)s].%(ext)s"),
        "noplaylist": True,
        "playlist_items": "1",
        "windowsfilenames": True,
        "quiet": True,
        "no_warnings": True,
        "noprogress": False,
        # Bundled modern ffmpeg: old system copies can't handle 1440p and 4K.
        "ffmpeg_location": imageio_ffmpeg.get_ffmpeg_exe(),
        # YouTube needs a JavaScript runtime; use whichever is installed.
        "js_runtimes": {"deno": {}, "node": {}},
    }
    if audio_only:
        options["format"] = "bestaudio/best"
        options["postprocessors"] = [
            {"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "192"}
        ]
    else:
        options["format"] = "bv*+ba/b"
        options["merge_output_format"] = "mp4"
        # Highest resolution first, then the most widely playable codecs.
        options["format_sort"] = ["res", "vcodec:h264", "acodec:m4a"]

    with YoutubeDL(options) as ydl:
        ydl.extract_info(url, download=True)


def main():
    print("YouTube downloader (press Enter on an empty line to quit)")
    while True:
        url = input("\nPaste link: ").strip().strip('"')
        if not url:
            break
        audio_only = input("Video or MP3? [v/m, Enter = video]: ").strip().lower().startswith("m")
        try:
            download(url, audio_only)
            print(f"Done. Saved in {SAVE_TO}")
        except DownloadError:
            pass  # yt-dlp has already printed the reason


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
