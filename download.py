import sys

def default_main():
    if len(sys.argv) < 2:
        print("Usage: python download.py <youtube-playlist-url>")
        print("It will download all videos in best available quality")
        sys.exit(1)

    url = sys.argv[1]

    # Dynamically import yt_dlp to be sure it's installed or fallback to a clear error Message
    try:
        import yt_dlp
    except ImportError:
        print("Error: The 'yt_dlp' library is not installed.")
        print("Please run: pip install yt-dlp")
        sys.exit(1)

    # Use basic configuration 
    #   'format' downloads best audio+video combo 
    #   'outtmpl' creates a folder with the playlist ID or name and puts numbered videos inside 
    ydl_opts = {
        'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        'outtmpl': '%(playlist_title)s/%(playlist_index)s - %(title)s.%(ext)s', 
        'ignoreerrors': True, # Skip unavailable videos 
        'quiet': False 
    }

    try:
        print(f"Starting download from playlist: {url}")
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print("Download finished!")
    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == "__main__":
    default_main()
