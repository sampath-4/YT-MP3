# Downlink — Local YouTube to MP3 Chrome Extension

A personal Chrome Extension (Manifest V3) paired with a local Python Flask backend that extracts and converts audio from the currently active YouTube tab into a 192kbps `.mp3` file using `yt-dlp` and `FFmpeg`.

---

## Architecture & Workflow

Because browser security policies restrict extensions from directly executing local command-line tools or accessing protected media streams, this project uses a two-part local bridge:

```text
[Active Chrome Tab] ──▶ [Chrome Extension (popup.js)]
                                │
                  HTTP POST (127.0.0.1:5000/download)
                                ▼
                    [Python Flask Server (server.py)]
                                │
             ┌──────────────────┴──────────────────┐
             ▼                                     ▼
   [yt-dlp: Fetch Audio]               [FFmpeg: Convert to .mp3]
             │                                     │
             └──────────────────┬──────────────────┘
                                ▼
                      [Saved to /downloads]
```

1. **Tab Capture:** The Chrome extension reads the URL of the active YouTube tab via `chrome.tabs.query`.
2. **Local Bridge:** Sends a `POST` request containing the video URL to `http://127.0.0`.
3. **Extraction & Conversion:** The Python backend invokes `yt-dlp` to download the best available audio stream and uses `FFmpeg` to convert it into a `192kbps` `.mp3` file.
4. **Live Status Tracking:** Background threading and a `/status` endpoint allow the extension popup to poll real-time download progress and conversion status.

---

## Project Structure

```text
mp3Extractor/
├── server.py               # Local Flask backend handling yt-dlp & FFmpeg
├── downloads/              # Output folder for converted MP3 files (auto-created)
├── .gitignore              # Ignores downloaded MP3s and Python cache files
├── README.md               # Project documentation
└── Extension/              # Unpacked Chrome Extension directory
    ├── manifest.json       # Manifest V3 configuration & permissions
    ├── popup.html          # Extension popup UI
    ├── popup.css           # Styling for the popup interface
    ├── popup.js            # Frontend logic & status polling
    └── icons/              # Extension toolbar icons (16, 32, 48, 128px)
```

---

## Prerequisites

* **Python 3.10+**
* **FFmpeg** (Required for audio extraction and MP3 encoding)
* **Google Chrome** (or any Chromium-based browser)

---

## Installation & Setup

### 1. Install FFmpeg
On Windows, install FFmpeg via `winget` in PowerShell:

```powershell
winget install Gyan.FFmpeg
```
*(Restart your terminal after installation so `ffmpeg` is available in your system PATH).*

### 2. Clone the Repository & Install Python Dependencies
```bash
git clone https://github.com/sampath-4/YT-MP3.git
pip install flask flask-cors yt-dlp
```

### 3. Start the Local Python Backend
Run the Flask server:

```bash
python server.py
```
The server will start listening at `http://127.0.0.1:5000`. Keep this terminal window open while using the extension.

### 4. Load the Extension into Chrome
1. Open Chrome and navigate to `chrome://extensions/`.
2. Toggle on **Developer mode** in the top-right corner.
3. Click **Load unpacked** and select the `Extension/` folder inside this repository.
4. Pin **Downlink** to your Chrome toolbar for quick access.

---

## Usage

1. Ensure `python server.py` is running in the background.
2. Open any YouTube video in Chrome.
3. Click the **Downlink** extension icon and press **Download this tab**.
4. Monitor the progress banner inside the popup (`Fetching video info...` → `Downloading...` → `Converting to MP3...` → `Completed`).
5. Find your `.mp3` file inside the `downloads/` folder.

---

## Disclaimer

This project is built strictly for **personal and educational use**. Downloading copyrighted content from YouTube may violate YouTube's Terms of Service. Do not distribute copyrighted audio or publish this extension to the Chrome Web Store.
