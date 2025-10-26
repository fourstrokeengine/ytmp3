#!/data/data/com.termux/files/usr/bin/bash
# Termux Setup Script for ytmp3
# Run this script once to set up everything you need

echo "=========================================="
echo "  YouTube to MP3 - Termux Setup"
echo "=========================================="
echo ""

# Update package lists
echo "📦 Updating package lists..."
pkg update -y

# Install required packages
echo ""
echo "📦 Installing required packages..."
pkg install -y python ffmpeg aria2

# Upgrade pip
echo ""
echo "🐍 Upgrading pip..."
pip install --upgrade pip

# Install Python requirements
echo ""
echo "🐍 Installing Python packages..."
pip install -r requirements.txt

# Make scripts executable
echo ""
echo "🔧 Making scripts executable..."
chmod +x ytmp3
chmod +x yt_to_mp3.py

# Create symbolic link in PATH (optional)
echo ""
read -p "📌 Create system-wide command 'ytmp3'? (y/n): " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    ln -sf "$(pwd)/ytmp3" "$PREFIX/bin/ytmp3"
    echo "✅ Done! You can now use 'ytmp3' from anywhere"
else
    echo "⚠️  Skipped. Use './ytmp3' from this directory"
fi

echo ""
echo "=========================================="
echo "  ✅ Setup Complete!"
echo "=========================================="
echo ""
echo "Usage:"
echo "  ./ytmp3                          # Interactive mode"
echo "  ./ytmp3 <youtube_url>           # Download single video"
echo "  ./ytmp3 <youtube_url> ~/Music   # Download to Music folder"
echo ""
echo "For maximum speed, aria2c is installed and will be used automatically!"
echo ""
