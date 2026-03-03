import sys
import os

try:
    import yt_dlp
except ImportError:
    print("Error: The 'yt_dlp' library is not installed.")
    print("\nPlease install it by running:")
    print("    python3 -m venv myenv")
    print("    source myenv/bin/activate")
    print("    pip install yt-dlp")
    print("\nThen run this script again using that virtual environment:")
    print("    python3 download_playlist.py <youtube-playlist-url>")
    sys.exit(1)

def download_playlist(url: str):
    print(f"Starting download for playlist: {url}")
    print("This will download all videos in the playlist in the best available quality.\n")
    
    ydl_opts = {
        # Combine best video (up to 1080p) and best audio (preferring mp4 formats)
        'format': 'bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/best[height<=1080][ext=mp4]/best[height<=1080]',
        
        # Directory structure: "PlaylistName/Index - Title.mp4"
        'outtmpl': '%(playlist_title)s/%(playlist_index)s - %(title)s.%(ext)s',
        
        # Continue downloading even if one video fails
        'ignoreerrors': True,
        
        # We don't want absolute silence, want to see progress
        'quiet': False,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("\nDownload finished successfully!")
    except Exception as e:
        print(f"\nAn error occurred during download: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 download_playlist.py <youtube-playlist-url>")
        print("Example: python3 download_playlist.py \"https://www.youtube.com/playlist?list=PLgUwDviBIf0rGlzIn_7rsaR2FQ5e6ZOL9\"")
        sys.exit(1)
        
    playlist_url = sys.argv[1]
    download_playlist(playlist_url)
