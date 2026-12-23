# YouTube Downloader

A small Python script that downloads YouTube videos from the command line. Paste a link, choose video or MP3, and the file is saved to your computer.

## Features

- MP4 video at the best available quality
- MP3 audio (192 kbps)
- Shows download progress
- Keeps asking for links until you quit
- Includes its own ffmpeg through `imageio-ffmpeg`, so there is no separate install

## Requirements

- Python 3.10 or newer
- [Node.js](https://nodejs.org/) or [Deno](https://deno.com/), which yt-dlp needs for YouTube

## Install

```
python -m pip install -r requirements.txt
```

## Use

```
python youtube_downloader.py
```

```
YouTube downloader (press Enter on an empty line to quit)

Paste link: https://www.youtube.com/watch?v=...
Video or MP3? [v/m, Enter = video]:
```

Press Enter for video or type `m` for MP3. Files are saved in a `downloads` folder next to the script. Playlists are not supported; it downloads one video at a time.

## Troubleshooting

YouTube changes often. If downloads stop working, update yt-dlp:

```
python -m pip install -U "yt-dlp[default]"
```

## Note

Only download videos you own or have permission to save. YouTube's terms of service restrict downloading.
