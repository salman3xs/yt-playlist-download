import sys
import os

try:
    import yt_dlp
except ImportError:
    print("YT_DLP not installed. Exiting setup mode.", file=sys.stderr)
    exit(1)

def download_playlist(url: str):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'outtmpl': '%(playlist)s/%(playlist_index)s - %(title)s.%(ext)s',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 run.py <playlist-url>")
        sys.exit(1)
    
    download_playlist(sys.argv[1])
