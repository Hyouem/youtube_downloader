# 🎵 YouTube Downloader Desktop

A desktop application built with Python and PyQt5 for downloading YouTube audio content in MP3 format.

This project supports:

- Single video downloads
- Playlist downloads
- Real MP3 conversion using FFmpeg
- Real-time progress bar
- Custom graphical interface

---

# 📸 Preview

![Screenshot_1](https://user-images.githubusercontent.com/96784797/183498887-9a9506ea-4881-4192-a9e0-24ff3499db51.png)

---

# 🚀 Technologies Used

- Python
- PyQt5
- Pytube
- FFmpeg

---

# 📦 Installation

## Clone the repository

```bash
git clone https://github.com/Hyouem/youtube_downloader.git
```

---

## Navigate to the project folder

```bash
cd youtube-downloader
```

---

## Install dependencies

```bash
pip install pyqt5 pytube
```

---

# ⚠️ FFmpeg Required

This project uses FFmpeg to perform real audio conversion to MP3 format.

## Download FFmpeg

https://www.gyan.dev/ffmpeg/builds/

Download:

```text
ffmpeg-release-essentials.zip
```

---

## Add FFmpeg to Windows PATH

Example:

```text
C:\ffmpeg\bin
```

Test installation:

```bash
ffmpeg -version
```

---

# ▶️ Running the Application

```bash
py main.py
```

---

# 🖥️ Features

✅ Single video download  
✅ Playlist download  
✅ Real MP3 conversion  
✅ Progress bar  
✅ Custom desktop interface  
✅ Multithreading to prevent UI freezing  

---

# 📁 Project Structure

```text
youtube-downloader/
│
├── assets/
│
├── interface.py
├── main.py
├── README.md
└── requirements.txt
```

---

# 📌 Future Improvements

- MP4 download support
- Video quality selection
- Modern dark theme
- Download history
- Video thumbnail preview
- Automatic EXE generation
- Migration from pytube to yt-dlp

---

# 🔧 Build Executable (.exe)

Install PyInstaller:

```bash
pip install pyinstaller
```

Generate executable:

```bash
pyinstaller --onefile --windowed main.py
```

The executable will be generated inside:

```text
dist/
```
