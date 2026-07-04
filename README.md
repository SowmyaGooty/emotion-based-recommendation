# 🎵 Emotion-Based Music Recommendation System

[![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![Spotify](https://img.shields.io/badge/Spotify-1DB954?style=flat&logo=spotify&logoColor=white)](https://spotify.com)

## 📌 Overview

A real-time **Emotion-Based Music Recommendation System** that detects your facial emotion using deep learning and recommends personalized music from **Spotify** based on your mood. Built with **Flask**, **DeepFace**, **OpenCV**, and the **Spotify API**.

---

## 🎭 Supported Emotions

| Emotion | Emoji | Music Style |
|---|---|---|
| Happy | 😊 | Upbeat pop, feel-good tracks |
| Sad | 😢 | Melancholic acoustic, soothing music |
| Angry | 😠 | Intense rock, high-energy tracks |
| Neutral | 😐 | Calm ambient, balanced music |
| Fear | 😨 | Calming meditation, peaceful music |
| Disgust | 🤢 | Positive vibes, feel-good pop |
| Surprise | 😲 | Exciting dance, dynamic tracks |

---

## 🔬 Features

| Feature | Description |
|---|---|
| 📡 **Live Webcam Detection** | Real-time facial emotion detection |
| 📷 **Image Upload** | Upload a photo for emotion detection |
| 🎵 **Spotify Integration** | Personalized track recommendations |
| 🎧 **Audio Preview** | 30-second track previews in-browser |
| 🎭 **Manual Selection** | Choose emotion manually for instant recommendations |
| 🔗 **Spotify Links** | Direct links to open tracks in Spotify |

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat&logo=flask&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat&logo=opencv&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat&logo=tensorflow&logoColor=white)
![Spotify](https://img.shields.io/badge/Spotify_API-1DB954?style=flat&logo=spotify&logoColor=white)

**Libraries Used:**
- `flask` — Web application framework
- `deepface` — Facial emotion recognition (CNN-based)
- `opencv-python` — Webcam and image processing
- `spotipy` — Spotify Web API integration
- `tensorflow` — Deep learning backend for DeepFace
- `numpy`, `Pillow` — Image processing utilities

---

## 🚀 How to Run

1. **Clone the repository**
```bash
git clone https://github.com/SowmyaGooty/emotion-music-recommendation.git
cd emotion-music-recommendation
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up Spotify API credentials**
   - Go to [Spotify Developer Dashboard](https://developer.spotify.com/dashboard)
   - Create a new app
   - Get your `Client ID` and `Client Secret`
   - Set environment variables:
```bash
export SPOTIFY_CLIENT_ID='your_client_id'
export SPOTIFY_CLIENT_SECRET='your_client_secret'
```

4. **Run the app**
```bash
python app.py
```

5. **Open in browser**
```
http://localhost:5000
```

---

## 📁 Project Structure

```
emotion-music-recommendation/
│
├── app.py                  # Main Flask application
├── templates/
│   └── index.html          # Frontend HTML template
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## 🎯 How It Works

```
📷 Webcam/Image
      ↓
🧠 DeepFace AI (CNN-based emotion detection)
      ↓
🎭 Emotion Classification
(Happy/Sad/Angry/Neutral/Fear/Disgust/Surprise)
      ↓
🎵 Spotify API Query
      ↓
🎧 Personalized Music Recommendations
```

---

## 🎯 Key Features

- ✅ **7 emotions** detected using DeepFace deep learning model
- ✅ **Real-time webcam** emotion detection
- ✅ **Spotify API** integration for live music recommendations
- ✅ **Audio previews** playable directly in browser
- ✅ **Image upload** option for offline emotion detection
- ✅ **Manual emotion selection** for instant recommendations
- ✅ **Modern dark UI** with responsive design

---

## 👩‍💻 Author

**Sowmya Gooty**
MS Engineering Data Science @ University of Houston
📧 sgooty@cougarnet.uh.edu
🔗 [LinkedIn](https://linkedin.com/in/sowmyagooty) | [GitHub](https://github.com/SowmyaGooty)

---

⭐ If you found this project useful, please consider giving it a star!
