import os
from flask import Flask, request, jsonify
from flask_cors import CORS
import yt_dlp

app = Flask(__name__)
CORS(app)  # Allows requests from your Chrome extension

DOWNLOAD_FOLDER = os.path.join(os.getcwd(), "downloads")
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

@app.route('/download', methods=['POST'])
def download_audio():
    data = request.json or {}
    # Checks 'url' first, or falls back to 'tabUrl'/'link' just in case
    url = data.get('url') or data.get('tabUrl') or data.get('link') or ''

    if "youtube.com" not in url and "youtu.be" not in url:
        return jsonify({"error": f"Invalid YouTube URL received: {url}"}), 400

    ydl_opts = {
        # Falls back to best combined audio+video if an audio-only stream isn't listed
        'format': 'bestaudio/best/best*',
        'outtmpl': os.path.join(DOWNLOAD_FOLDER, '%(title)s.%(ext)s'),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'noplaylist': True,
    }



    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            title = info.get('title', 'audio')
        return jsonify({"status": "success", "title": title})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(port=5000)
