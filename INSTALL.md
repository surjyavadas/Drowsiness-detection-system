╔══════════════════════════════════════════════════════════════════════════╗
║          DROWSINESS DETECTOR - QUICK START GUIDE FOR WINDOWS            ║
╚══════════════════════════════════════════════════════════════════════════╝

✅ COMPLETE PROJECT FILES CREATED IN: C:\DrowsinessDetectorPython\

📋 PROJECT STRUCTURE:
  ├── main.py                    ← Main application (RUN THIS!)
  ├── utils.py                   ← Utility functions for EAR/MAR/pose
  ├── setup.py                   ← Automatic setup script
  ├── generate_alarm.py          ← Generate alarm sound
  ├── requirements.txt           ← Python dependencies
  ├── SETUP_WINDOWS.bat          ← Windows batch setup (RECOMMENDED)
  ├── README.md                  ← Documentation
  └── INSTALL.md                 ← This file

═══════════════════════════════════════════════════════════════════════════

🚀 INSTALLATION STEPS (Choose One Method):

METHOD 1: AUTOMATIC (EASIEST - Windows Only)
─────────────────────────────────────────────
1. Double-click: SETUP_WINDOWS.bat
2. Wait for all packages to install
3. The alarm sound will be auto-generated
4. Run: python main.py

METHOD 2: MANUAL (All Platforms)
─────────────────────────────────────────────
1. Make sure Python 3.10+ is installed:
   Download: https://www.python.org/downloads/
   ⚠️  CHECK "Add Python to PATH" during installation!

2. Open Command Prompt/PowerShell in this folder

3. Create virtual environment (OPTIONAL but RECOMMENDED):
   python -m venv venv
   venv\Scripts\activate

4. Upgrade pip:
   python -m pip install --upgrade pip

5. Install dependencies:
   pip install -r requirements.txt

6. Generate alarm sound:
   python generate_alarm.py

7. Run the application:
   python main.py

═══════════════════════════════════════════════════════════════════════════

⚠️  PYTHON INSTALLATION VERIFICATION:
─────────────────────────────────────

Check if Python is properly installed:
  python --version
  pip --version

Both should show Python 3.10 or higher.

═══════════════════════════════════════════════════════════════════════════

📦 DEPENDENCIES THAT WILL BE INSTALLED:

  opencv-python==4.8.1.78      → Computer vision & video processing
  mediapipe==0.10.9             → Face detection & landmarks
  numpy==1.24.3                 → Numerical computing
  playsound==1.2.2              → Audio playback
  scipy==1.11.4                 → Scientific computing (for distance calc)

═══════════════════════════════════════════════════════════════════════════

▶️  RUNNING THE APPLICATION:

python main.py

Expected output:
  🎥 Camera initialized successfully
  📊 Frame size: 1280x720
  ⚙️  EAR Threshold: 0.2, MAR Threshold: 0.5
  🔊 Alarm triggers after 15 frames of drowsiness
  Press 'Q' or 'ESC' to exit

═══════════════════════════════════════════════════════════════════════════

🎮 CONTROLS DURING EXECUTION:

  Q        → Exit application
  ESC      → Exit application
  (No other controls needed - fully automatic!)

═══════════════════════════════════════════════════════════════════════════

📊 ON-SCREEN DISPLAY:

Top-Left Panel:
  EAR    → Eye Aspect Ratio (0.0-1.0) - LOWER = eyes closed ❌
  MAR    → Mouth Aspect Ratio (0.0-1.0) - HIGHER = mouth open 😮
  Pitch  → Head vertical tilt angle
  Yaw    → Head horizontal rotation angle
  Roll   → Head side-to-side tilt angle

Top-Right:
  FPS    → Frames per second (performance metric)

Center Screen (When drowsy):
  🔴 EYES CLOSED!        → Eyes detected as closed
  🔴 YAWNING!             → Yawning detected

Visual Indicators:
  🟢 Green bounding box around face
  🔴 Red dots on facial landmarks (468 points)
  🔵 Blue line   → Yaw (left/right rotation)
  🟢 Green line  → Pitch (up/down tilt)
  🔴 Red line    → Roll (side tilt)

═══════════════════════════════════════════════════════════════════════════

⚙️  CONFIGURATION (Edit in main.py):

  EAR_THRESHOLD = 0.2          # Eye closure threshold
                                # Lower = more sensitive to closed eyes
                                # Higher = less sensitive
  
  MAR_THRESHOLD = 0.5          # Yawning detection threshold
                                # Lower = more sensitive to yawning
                                # Higher = less sensitive
  
  FRAME_LIMIT = 15             # Consecutive frames before alarm
                                # Lower = alarm triggers faster
                                # Higher = alarm triggers slower
  
  FRAME_WIDTH = 1280           # Camera frame width (pixels)
  FRAME_HEIGHT = 720           # Camera frame height (pixels)

═══════════════════════════════════════════════════════════════════════════

🔊 ALARM BEHAVIOR:

When drowsiness is detected:
  • Frame counter increments
  • Alert message appears on screen
  • After FRAME_LIMIT consecutive frames:
    ✅ Beep sound plays (or alarm.wav if available)
    ✅ Console message: "🚨 ALARM TRIGGERED!"
    ✅ Continues until eyes open or mouth closes

═══════════════════════════════════════════════════════════════════════════

🐛 TROUBLESHOOTING:

❌ "Python is not recognized"
   ✅ Solution: Add Python to PATH
      - Windows Settings → Apps → Advanced app settings → App execution aliases
      - Toggle off "App Installer" shortcuts
      - OR reinstall Python with "Add Python to PATH" checked

❌ "No module named 'cv2'" or "No module named 'mediapipe'"
   ✅ Solution: Run pip install again
      pip install -r requirements.txt

❌ "Camera not detected"
   ✅ Solutions:
      - Check if camera is connected and working
      - Check camera permissions in Windows Privacy settings
      - Try: python main.py  (may take a moment to initialize)
      - If multiple cameras, look for cap.set() in main.py

❌ "Alarm sound not playing"
   ✅ Solutions:
      - Check system volume
      - Try: python generate_alarm.py
      - Check if alarm.wav file exists in project folder
      - Audio will use system beep as fallback

❌ "Low FPS / Slow performance"
   ✅ Solutions:
      - Reduce FRAME_WIDTH and FRAME_HEIGHT in main.py
      - Close other CPU-intensive applications
      - Update GPU drivers

═══════════════════════════════════════════════════════════════════════════

💡 TIPS FOR BEST RESULTS:

1. Good Lighting
   - Ensure adequate lighting on your face
   - Avoid backlighting (window behind you)

2. Camera Position
   - Position camera at eye level
   - Keep face clearly visible in frame
   - Distance: 30-60 cm from camera

3. Tuning Sensitivity
   - Start with default values
   - If false positives: Increase thresholds
   - If missing detections: Decrease thresholds

4. Performance
   - Lower resolution for older computers
   - Close unnecessary programs
   - Use wired connection if on networked camera

═══════════════════════════════════════════════════════════════════════════

📞 SUPPORT:

If you encounter issues:
1. Check console output for error messages
2. Verify all dependencies are installed: pip list
3. Update packages: pip install --upgrade -r requirements.txt
4. Reinstall from scratch if needed:
   - Delete venv folder (if created)
   - Run SETUP_WINDOWS.bat again

═══════════════════════════════════════════════════════════════════════════

✨ FEATURES INCLUDED:

✅ Real-time facial detection (MediaPipe Face Mesh)
✅ Eye closure detection (Eye Aspect Ratio)
✅ Yawning detection (Mouth Aspect Ratio)
✅ Head pose estimation (3D head rotation)
✅ Visual overlay with landmarks and bounding box
✅ Color-coded alerts (Green/Red)
✅ Configurable thresholds and parameters
✅ FPS counter for performance monitoring
✅ Alarm sound for alert notification
✅ Smooth, responsive UI
✅ Fully commented code
✅ Professional appearance

═══════════════════════════════════════════════════════════════════════════

🎯 NEXT STEPS:

1. Run: python main.py
2. Position your face in the camera
3. Try closing your eyes - watch EAR value drop
4. Try yawning - watch MAR value increase
5. Move your head - watch Pitch/Yaw/Roll angles
6. Let drowsiness trigger naturally or test thresholds

═══════════════════════════════════════════════════════════════════════════

Enjoy your Drowsiness Detector! 👁️ 😴 🚨

═══════════════════════════════════════════════════════════════════════════
