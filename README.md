# Drowsiness Detector - Python

A real-time drowsiness detection system using OpenCV and MediaPipe Face Mesh.

## 🎯 Features
- **Real-time facial detection** using MediaPipe Face Mesh
- **Eye Aspect Ratio (EAR)** to detect closed eyes
- **Mouth Aspect Ratio (MAR)** to detect yawning
- **Head Pose Estimation** with pose direction visualization
- **Alarm notification** when drowsiness is detected
- **FPS counter** for performance monitoring
- **Professional UI overlay** with color-coded alerts

## 📋 System Requirements
- Python 3.10 or higher
- Windows 10/11
- Webcam/Camera device

## 🚀 Installation

### Step 1: Clone/Download the Project
```bash
cd C:\DrowsinessDetectorPython
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

### Start the Drowsiness Detector:
```bash
python main.py
```

## 🎮 Controls
- **Q** - Exit the application
- **ESC** - Exit the application

## 📊 On-Screen Display
The application shows:
- **EAR** (Eye Aspect Ratio) - Lower values indicate closed eyes
- **MAR** (Mouth Aspect Ratio) - Higher values indicate yawning
- **Head Tilt** - Head rotation angle in degrees
- **FPS** - Frames per second
- **Alerts** - Red text messages for drowsiness detection

## ⚙️ Configuration
Edit these constants in `main.py`:
- `EAR_THRESHOLD = 0.2` - Eye closure detection threshold
- `MAR_THRESHOLD = 0.5` - Yawning detection threshold
- `FRAME_LIMIT = 10` - Frames of drowsiness before alarm

## 🔊 Alarm Sound
The alarm plays when drowsiness is detected for more than FRAME_LIMIT consecutive frames.

## 📝 File Structure
```
DrowsinessDetectorPython/
├── main.py              # Main application with camera and UI
├── utils.py             # EAR, MAR, and pose calculations
├── alarm.wav            # Alarm sound file
├── requirements.txt     # Python dependencies
└── README.md            # This file
```

## 🐛 Troubleshooting

### Camera Not Detected
- Check if your webcam is connected
- Try `python main.py --camera 1` if you have multiple cameras

### Alarm Not Playing
- Ensure `alarm.wav` is in the project directory
- Check audio output volume

### Performance Issues
- Reduce video resolution in `main.py` (change `frame_width` and `frame_height`)
- Reduce frame processing frequency

## 📄 License
MIT License - Free to use and modify

## 🙏 Dependencies
- OpenCV (cv2) - Computer vision
- MediaPipe - Face detection and landmarks
- NumPy - Numerical computing
- SciPy - Scientific computing
- playsound - Audio playback

---
**Happy Drowsiness Detection! 😴🚨**
