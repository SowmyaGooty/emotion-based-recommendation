from flask import Flask, render_template, Response, jsonify, request
import cv2
import numpy as np
from deepface import DeepFace
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
import os
import base64
from collections import Counter

app = Flask(__name__)

# ─────────────────────────────────────────
# Spotify API Configuration
# ─────────────────────────────────────────
SPOTIFY_CLIENT_ID = os.getenv('SPOTIFY_CLIENT_ID', 'your_client_id_here')
SPOTIFY_CLIENT_SECRET = os.getenv('SPOTIFY_CLIENT_SECRET', 'your_client_secret_here')

sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id=SPOTIFY_CLIENT_ID,
    client_secret=SPOTIFY_CLIENT_SECRET
))

# ─────────────────────────────────────────
# Emotion to Music Mapping
# ─────────────────────────────────────────
EMOTION_MUSIC_MAP = {
    'happy': {
        'query': 'happy upbeat pop',
        'genre': 'pop',
        'color': '#FFD700',
        'emoji': '😊',
        'description': 'Upbeat and joyful tracks!'
    },
    'sad': {
        'query': 'sad melancholic acoustic',
        'genre': 'acoustic',
        'color': '#4169E1',
        'emoji': '😢',
        'description': 'Soothing melancholic tracks'
    },
    'angry': {
        'query': 'intense rock metal energy',
        'genre': 'rock',
        'color': '#FF4500',
        'emoji': '😠',
        'description': 'High energy intense tracks!'
    },
    'neutral': {
        'query': 'calm relaxing ambient',
        'genre': 'ambient',
        'color': '#808080',
        'emoji': '😐',
        'description': 'Calm and balanced tracks'
    },
    'fear': {
        'query': 'calming peaceful meditation',
        'genre': 'meditation',
        'color': '#9370DB',
        'emoji': '😨',
        'description': 'Calming and soothing tracks'
    },
    'disgust': {
        'query': 'feel good positive vibes',
        'genre': 'pop',
        'color': '#32CD32',
        'emoji': '🤢',
        'description': 'Feel-good positive tracks!'
    },
    'surprise': {
        'query': 'exciting energetic dance',
        'genre': 'dance',
        'color': '#FF69B4',
        'emoji': '😲',
        'description': 'Exciting and dynamic tracks!'
    }
}

# ─────────────────────────────────────────
# Global state
# ─────────────────────────────────────────
current_emotion = 'neutral'
emotion_history = []
camera = None

# ─────────────────────────────────────────
# Helper Functions
# ─────────────────────────────────────────
def get_recommendations(emotion, limit=6):
    """Get Spotify track recommendations based on emotion."""
    try:
        music_info = EMOTION_MUSIC_MAP.get(emotion, EMOTION_MUSIC_MAP['neutral'])
        results = sp.search(
            q=music_info['query'],
            type='track',
            limit=limit
        )

        tracks = []
        for item in results['tracks']['items']:
            track = {
                'name': item['name'],
                'artist': item['artists'][0]['name'],
                'album': item['album']['name'],
                'preview_url': item['preview_url'],
                'spotify_url': item['external_urls']['spotify'],
                'image': item['album']['images'][0]['url'] if item['album']['images'] else None,
                'duration': item['duration_ms'] // 1000
            }
            tracks.append(track)

        return tracks, music_info

    except Exception as e:
        print(f"Spotify error: {e}")
        return [], EMOTION_MUSIC_MAP.get(emotion, EMOTION_MUSIC_MAP['neutral'])


def detect_emotion_from_frame(frame):
    """Detect emotion from a video frame using DeepFace."""
    try:
        result = DeepFace.analyze(
            frame,
            actions=['emotion'],
            enforce_detection=False,
            silent=True
        )

        if isinstance(result, list):
            result = result[0]

        dominant_emotion = result.get('dominant_emotion', 'neutral').lower()
        all_emotions = result.get('emotion', {})

        return dominant_emotion, all_emotions

    except Exception as e:
        return 'neutral', {}


def generate_frames():
    """Generator for webcam frames with emotion detection."""
    global current_emotion, camera

    camera = cv2.VideoCapture(0)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )

    frame_count = 0

    while True:
        success, frame = camera.read()
        if not success:
            break

        frame_count += 1

        # Detect emotion every 10 frames for performance
        if frame_count % 10 == 0:
            emotion, all_emotions = detect_emotion_from_frame(frame)
            current_emotion = emotion
            emotion_history.append(emotion)

            if len(emotion_history) > 50:
                emotion_history.pop(0)

        # Draw face rectangles
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Overlay emotion text
        emotion_info = EMOTION_MUSIC_MAP.get(current_emotion, EMOTION_MUSIC_MAP['neutral'])
        label = f"{emotion_info['emoji']} {current_emotion.upper()}"
        cv2.putText(frame, label, (10, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
        cv2.putText(frame, "Press 'Get Music' for recommendations",
                    (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        _, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' +
               frame_bytes + b'\r\n')


# ─────────────────────────────────────────
# Routes
# ─────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html', emotions=EMOTION_MUSIC_MAP)


@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/get_emotion')
def get_emotion():
    return jsonify({
        'emotion': current_emotion,
        'emoji': EMOTION_MUSIC_MAP.get(current_emotion, {}).get('emoji', '😐'),
        'color': EMOTION_MUSIC_MAP.get(current_emotion, {}).get('color', '#808080'),
        'description': EMOTION_MUSIC_MAP.get(current_emotion, {}).get('description', '')
    })


@app.route('/get_recommendations')
def get_music_recommendations():
    emotion = request.args.get('emotion', current_emotion)
    tracks, music_info = get_recommendations(emotion)
    return jsonify({
        'emotion': emotion,
        'tracks': tracks,
        'music_info': music_info
    })


@app.route('/detect_from_image', methods=['POST'])
def detect_from_image():
    """Detect emotion from uploaded image."""
    if 'file' not in request.files:
        return jsonify({'error': 'No file'}), 400

    file = request.files['file']
    img_array = np.frombuffer(file.read(), np.uint8)
    frame = cv2.imdecode(img_array, cv2.IMREAD_COLOR)

    emotion, all_emotions = detect_emotion_from_frame(frame)
    tracks, music_info = get_recommendations(emotion)

    return jsonify({
        'emotion': emotion,
        'all_emotions': all_emotions,
        'tracks': tracks,
        'music_info': music_info
    })


@app.route('/stop_camera')
def stop_camera():
    global camera
    if camera:
        camera.release()
        camera = None
    return jsonify({'status': 'Camera stopped'})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
