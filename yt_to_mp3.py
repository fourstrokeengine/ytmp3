#!/usr/bin/env python3
"""
YouTube to MP3 Converter - Terminal Application
Optimized for mobile devices with maximum download speed
Supports single videos and playlists with parallel downloads
Requires: yt-dlp, ffmpeg, aria2c (optional but recommended for speed)
Install: pip install yt-dlp
"""

import sys
import os
import subprocess
from pathlib import Path

def check_dependencies():
    """Check if required dependencies are installed."""
    has_aria2c = False

    try:
        subprocess.run(['yt-dlp', '--version'],
                      capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Error: yt-dlp is not installed.")
        print("Install it with: pip install yt-dlp")
        return False, False

    try:
        subprocess.run(['ffmpeg', '-version'],
                      capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("Error: ffmpeg is not installed.")
        print("On Termux: pkg install ffmpeg")
        print("On other systems: https://ffmpeg.org/download.html")
        return False, False

    # Check for aria2c (optional but highly recommended for speed)
    try:
        subprocess.run(['aria2c', '--version'],
                      capture_output=True, check=True)
        has_aria2c = True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("\n⚠️  Warning: aria2c is not installed.")
        print("   For MAXIMUM DOWNLOAD SPEED, install aria2c:")
        print("   On Termux: pkg install aria2")
        print("   Downloads will be 3-5x slower without it!\n")

    return True, has_aria2c

def is_playlist(url):
    """Check if URL is a playlist."""
    return 'playlist' in url.lower() or 'list=' in url

def download_youtube_to_mp3(url, output_dir='.', use_aria2c=False):
    """Download YouTube video(s) and convert to MP3 with maximum speed."""
    output_path = Path(output_dir).resolve()
    output_path.mkdir(parents=True, exist_ok=True)

    # Different output templates for playlist vs single video
    if is_playlist(url):
        output_template = str(output_path / '%(playlist)s' / '%(playlist_index)s - %(title)s.%(ext)s')
        print(f"\n📋 Detected playlist URL")
    else:
        output_template = str(output_path / '%(title)s.%(ext)s')
        print(f"\n🎵 Detected single video URL")

    cmd = [
        'yt-dlp',
        # User agent to avoid blocks
        '--user-agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',

        # MAXIMUM SPEED OPTIMIZATION
        '--no-limit-rate',  # No rate limiting whatsoever
        '--concurrent-fragments', '16',  # Maximum concurrent fragments
        '--buffer-size', '64K',  # Larger buffer for faster processing

        # NETWORK OPTIMIZATION
        '--retries', '15',  # More retries for reliability
        '--fragment-retries', '15',
        '--retry-sleep', '2',  # Shorter retry delay
        '--socket-timeout', '20',  # Faster timeout

        # FORMAT OPTIMIZATION - Choose fastest to download
        '--format', 'bestaudio[ext=m4a]/bestaudio[ext=webm]/bestaudio',  # Prefer formats that don't need conversion
        '--prefer-free-formats',

        # CONNECTION OPTIMIZATION
        '--no-check-certificate',
        '--http-chunk-size', '10M',  # Larger chunks = fewer requests

        # Audio extraction and quality
        '-x',  # Extract audio
        '--audio-format', 'mp3',
        '--audio-quality', '0',  # Best quality (192-256kbps)

        # Metadata (may slow down slightly but worth it)
        '--embed-thumbnail',
        '--add-metadata',

        # Output
        '-o', output_template,

        # Progress display
        '--newline',  # Better for mobile terminals
        '--console-title',  # Show progress in terminal title

        url
    ]

    # ARIA2C INTEGRATION - 3-5x FASTER DOWNLOADS
    if use_aria2c:
        cmd.extend([
            '--external-downloader', 'aria2c',
            '--external-downloader-args',
            'aria2c:--max-connection-per-server=16 --min-split-size=1M --split=16 --max-concurrent-downloads=16 --continue=true --max-tries=10 --retry-wait=2 --timeout=20 --connect-timeout=10'
        ])
        print(f"⚡ TURBO MODE: Using aria2c with 16 connections per download")

    # Add playlist options
    if is_playlist(url):
        cmd.extend([
            '--yes-playlist',
            '--playlist-items', '1:',  # Download all items
            '--no-overwrites',  # Skip already downloaded
        ])
    else:
        cmd.extend(['--no-playlist'])

    try:
        print(f"\nDownloading and converting: {url}")
        if use_aria2c:
            print(f"🚀 MAXIMUM SPEED MODE: aria2c + 16 fragments + optimized settings")
        else:
            print(f"🚀 FAST MODE: 16 fragments + optimized settings")
        print(f"💾 Output: {output_path}")
        print("-" * 70)
        subprocess.run(cmd, check=True)
        print("-" * 70)
        print(f"✅ Successfully converted to MP3!")
        print(f"📂 Saved to: {output_path}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Error during conversion: {e}")
        print("\n🔧 Troubleshooting tips:")
        print("  • Check your internet connection")
        print("  • Verify the YouTube URL is correct")
        print("  • Try updating yt-dlp: pip install -U yt-dlp")
        if use_aria2c:
            print("  • If aria2c is causing issues, run without it")
        return False
    except KeyboardInterrupt:
        print("\n\n⚠️  Download cancelled by user.")
        return False

def get_playlist_info(url):
    """Get basic playlist information."""
    try:
        result = subprocess.run(
            ['yt-dlp', '--flat-playlist', '--print', 'playlist_count', url],
            capture_output=True, text=True, check=True, timeout=15
        )
        count = result.stdout.strip()
        if count:
            return int(count)
    except:
        pass
    return None

def main():
    print("=" * 70)
    print("YouTube to MP3 Converter - MAXIMUM SPEED Edition")
    print("🚀 Turbo downloads | 📱 Termux optimized | 🎵 Playlists supported")
    print("=" * 70)

    deps_ok, has_aria2c = check_dependencies()
    if not deps_ok:
        sys.exit(1)

    if len(sys.argv) > 1:
        url = sys.argv[1]
        output_dir = sys.argv[2] if len(sys.argv) > 2 else '.'
    else:
        print("\nUsage:")
        print("  python yt_to_mp3.py <youtube_url> [output_directory]")
        print("\nExamples:")
        print("  Single video:")
        print("    python yt_to_mp3.py https://www.youtube.com/watch?v=dQw4w9WgXcQ")
        print("\n  Playlist:")
        print("    python yt_to_mp3.py https://www.youtube.com/playlist?list=PLxxxxxx")
        print("    python yt_to_mp3.py https://www.youtube.com/playlist?list=PLxxxxxx ~/Music")
        print("\nInteractive mode:")

        url = input("\nEnter YouTube URL (video or playlist): ").strip()
        if not url:
            print("❌ No URL provided. Exiting.")
            sys.exit(1)

        output_dir = input("Output directory (press Enter for current): ").strip()
        if not output_dir:
            output_dir = '.'

    # Show playlist info if it's a playlist
    if is_playlist(url):
        print("\n🔍 Checking playlist...")
        count = get_playlist_info(url)
        if count:
            print(f"📊 Found {count} videos in playlist")
            confirm = input(f"\nDownload all {count} videos? (y/n): ").strip().lower()
            if confirm != 'y':
                print("⚠️  Download cancelled.")
                sys.exit(0)

    success = download_youtube_to_mp3(url, output_dir, use_aria2c=has_aria2c)
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()
