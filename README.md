# YouTube to MP3 Converter 🎵

Fast and easy YouTube to MP3 converter optimized for **Android/Termux**. Download single videos or entire playlists with **maximum speed** using multi-connection downloads.

## Features ✨

- **⚡ TURBO SPEED**: Uses aria2c with 16 simultaneous connections per download (3-5x faster)
- **📱 Termux Optimized**: Designed specifically for Android devices
- **🎵 Playlist Support**: Download entire playlists with one command
- **💎 High Quality**: Best available audio quality (192-256kbps MP3)
- **📝 Smart Metadata**: Automatically embeds thumbnails and metadata
- **🚫 No Rate Limiting**: Download as fast as your connection allows
- **📂 Auto Organization**: Playlists are organized in folders
- **⏸️ Resume Support**: Automatically resumes interrupted downloads

## Speed Comparison 🚀

| Mode | Speed | Requirements |
|------|-------|--------------|
| **TURBO** | 🔥🔥🔥 **3-5x faster** | aria2c installed (recommended) |
| **FAST** | 🔥 Standard fast | yt-dlp only |

## Quick Start (Termux) 📱

### 1. Install Termux
Download from [F-Droid](https://f-droid.org/packages/com.termux/) (NOT Google Play)

### 2. Install Git
```bash
pkg install git
```

### 3. Clone This Repository
```bash
cd ~
git clone https://github.com/yourusername/ytmp3.git
cd ytmp3
```

### 4. Run Setup Script
```bash
chmod +x setup_termux.sh
./setup_termux.sh
```

This will install:
- Python
- ffmpeg (audio processing)
- aria2 (turbo downloads)
- yt-dlp (YouTube downloader)

### 5. Start Using!
```bash
./ytmp3
```

## Usage 📖

### Interactive Mode (Easiest)
```bash
./ytmp3
```
Just run the command and follow the prompts!

### Command Line Mode

**Download single video:**
```bash
./ytmp3 "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

**Download to specific folder:**
```bash
./ytmp3 "https://www.youtube.com/watch?v=dQw4w9WgXcQ" ~/Music
```

**Download playlist:**
```bash
./ytmp3 "https://www.youtube.com/playlist?list=PLxxxxxx" ~/Music/Playlists
```

### System-Wide Command (Optional)
If you chose to create a system-wide command during setup:
```bash
ytmp3 "https://youtube.com/..."
```

## Advanced Usage 🔧

### Direct Python Script
```bash
python yt_to_mp3.py "https://youtube.com/..." ~/Music
```

### Storage Permissions in Termux
To save files to your phone's Music folder:
```bash
termux-setup-storage
./ytmp3 "https://youtube.com/..." ~/storage/music
```

## File Organization 📂

**Single videos:**
```
output_directory/
└── Video Title.mp3
```

**Playlists:**
```
output_directory/
└── Playlist Name/
    ├── 01 - First Video.mp3
    ├── 02 - Second Video.mp3
    └── 03 - Third Video.mp3
```

## Troubleshooting 🔧

### "Error: yt-dlp is not installed"
```bash
pip install -U yt-dlp
```

### "Error: ffmpeg is not installed"
```bash
pkg install ffmpeg
```

### Downloads are slow
Install aria2 for turbo speed:
```bash
pkg install aria2
```

### "Permission denied"
Make scripts executable:
```bash
chmod +x ytmp3 yt_to_mp3.py
```

### Video is blocked or unavailable
Try updating yt-dlp:
```bash
pip install -U yt-dlp
```

### Storage access denied
Grant storage permission:
```bash
termux-setup-storage
```

## Performance Tips 💡

1. **Install aria2** for maximum speed (3-5x faster):
   ```bash
   pkg install aria2
   ```

2. **Use WiFi** for best download speeds

3. **Keep yt-dlp updated**:
   ```bash
   pip install -U yt-dlp
   ```

4. **Free up storage** - Downloads can be large

5. **Close other apps** to free up memory on your phone

## Requirements 📋

- **Termux** (from F-Droid)
- **Python 3** (installed via pkg)
- **ffmpeg** (installed via pkg)
- **yt-dlp** (installed via pip)
- **aria2** (optional but highly recommended)

## FAQ ❓

**Q: Why F-Droid instead of Google Play?**
A: Google Play version of Termux is outdated and broken.

**Q: Can I download multiple playlists at once?**
A: Run the script in multiple Termux sessions for parallel downloads.

**Q: What audio quality do I get?**
A: Best available quality, typically 192-256kbps MP3.

**Q: Can I download videos (MP4)?**
A: This script is MP3-only. Check out yt-dlp for video downloads.

**Q: Is this legal?**
A: Only download content you have the right to download. Respect copyright laws.

**Q: How much storage do I need?**
A: ~5-10MB per song, ~50-100MB per album/playlist.

**Q: Does this work on PC?**
A: Yes! Works on Linux, macOS, and Windows (with Python installed).

## Support 🆘

Having issues? Try:
1. Update all packages: `pkg upgrade`
2. Update yt-dlp: `pip install -U yt-dlp`
3. Check your internet connection
4. Verify the YouTube URL is correct
5. Make sure you have enough storage space

## License 📄

This project is open source and available under the MIT License.

## Contributing 🤝

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

## Credits 🙏

Built with:
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - YouTube downloader
- [ffmpeg](https://ffmpeg.org/) - Audio processing
- [aria2](https://aria2.github.io/) - Fast downloads

---

**Made with ❤️ for Android/Termux users**

*Download responsibly. Respect copyright laws and YouTube's Terms of Service.*
