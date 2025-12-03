"""
Real-time Drowsiness Detector using OpenCV Cascade Classifiers.
Detects eye closure in real-time without external face detection libraries.
Compatible with Python 3.13+
"""

import cv2
import numpy as np
import time
import math
import os
import winsound

# ===================== CONFIGURATION CONSTANTS =====================

# EAR threshold for detecting closed eyes (lower = more sensitive)
EAR_THRESHOLD = 0.2

# Number of consecutive frames required to trigger alarm
FRAME_LIMIT = 2

# Video resolution settings
FRAME_WIDTH = 800
FRAME_HEIGHT = 600

# ===================== LOAD CASCADE CLASSIFIERS =====================

cascade_path = cv2.data.haarcascades

face_cascade = cv2.CascadeClassifier(
    os.path.join(cascade_path, 'haarcascade_frontalface_default.xml')
)
eye_cascade = cv2.CascadeClassifier(
    os.path.join(cascade_path, 'haarcascade_eye.xml')
)

# ===================== GLOBAL VARIABLES =====================

# Counter for consecutive drowsy frames
drowsy_frame_count = 0

# Flag to control alarm playing
alarm_playing = False

# Performance metrics
fps = 0
frame_count = 0
prev_time = time.time()

# ===================== UTILITY FUNCTIONS =====================

def play_alarm():
    """
    Play alarm sound to alert user of drowsiness.
    Uses Windows beep sound for compatibility.
    """
    try:
        # Play beep sound: frequency 1000 Hz for 500ms
        winsound.Beep(1000, 500)
    except:
        print("[ALARM] Drowsiness detected!")


def detect_eyes_in_roi(frame, face, eye_cascade):
    """
    Detect eyes within a face region of interest.
    
    Args:
        frame: Input video frame
        face: Face region (x, y, w, h)
        eye_cascade: Eye cascade classifier
        
    Returns:
        list: Eyes found in the face region
    """
    x, y, w, h = face
    roi = frame[y:y+h, x:x+w]
    eyes = eye_cascade.detectMultiScale(roi, 1.1, 4)
    return eyes, roi


def draw_metrics(frame, eye_count, drowsy, fps_value, drowsy_frame_count):
    """
    Draw on-screen metrics and alerts.
    
    Args:
        frame: Input video frame
        eye_count: Number of eyes detected
        drowsy: Boolean indicating drowsiness state
        fps_value: Frames per second
        drowsy_frame_count: Number of consecutive drowsy frames
    """
    h, w, _ = frame.shape
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 0.7
    thickness = 2
    
    # Define colors (BGR format)
    GREEN = (0, 255, 0)
    RED = (0, 0, 255)
    YELLOW = (0, 255, 255)
    WHITE = (255, 255, 255)
    
    # Top-left metrics
    y_offset = 30
    
    # Eyes detected
    eyes_text = f"Eyes Detected: {eye_count}"
    eyes_color = GREEN if eye_count == 2 else RED
    cv2.putText(frame, eyes_text, (10, y_offset), font, font_scale, eyes_color, thickness)
    
    # Show drowsy frame count
    y_offset += 35
    drowsy_text = f"Drowsy Frames: {drowsy_frame_count}"
    cv2.putText(frame, drowsy_text, (10, y_offset), font, font_scale, WHITE, thickness)
    
    # FPS counter (top-right)
    fps_text = f"FPS: {fps_value:.1f}"
    cv2.putText(frame, fps_text, (w - 200, 30), font, font_scale, YELLOW, thickness)
    
    # Drowsiness alerts (center-top)
    # Always show EYES CLOSED if eyes not detected
    if eye_count < 2:
        alert_y = 100
        cv2.putText(frame, "EYES CLOSED!", (w // 2 - 150, alert_y),
                   font, 1.2, RED, 3)
        alert_y += 50
        
        # Alarm triggered alert
        if drowsy_frame_count >= FRAME_LIMIT:
            cv2.putText(frame, "ALARM TRIGGERED!", (w // 2 - 180, alert_y),
                       font, 1.2, RED, 3)


def main():
    """
    Main function: Initialize camera, process frames, and run drowsiness detection.
    """
    global drowsy_frame_count, alarm_playing, fps, frame_count, prev_time
    
    # Initialize video capture (0 = default camera)
    cap = cv2.VideoCapture(0)
    
    # Set camera properties
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
    cap.set(cv2.CAP_PROP_FPS, 30)
    
    # Check if camera opened successfully
    if not cap.isOpened():
        print("ERROR: Could not open camera!")
        return
    
    print("🎥 Camera initialized successfully")
    print(f"📊 Frame size: {FRAME_WIDTH}x{FRAME_HEIGHT}")
    print(f"⚙️  EAR Threshold: {EAR_THRESHOLD}")
    print(f"🔊 Alarm triggers after {FRAME_LIMIT} frames of drowsiness")
    print("Press 'Q' or 'ESC' to exit\n")
    
    while True:
        # Read frame from camera
        ret, frame = cap.read()
        
        if not ret:
            print("ERROR: Failed to read frame")
            break
        
        # Flip frame horizontally for mirror effect
        frame = cv2.flip(frame, 1)
        
        # Convert to grayscale for detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # ===================== FACE DETECTION =====================
        
        # Detect faces in the frame
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        eye_count = 0
        drowsy = False
        
        # Draw face rectangles and detect eyes
        for face in faces:
            x, y, w, h = face
            
            # Draw green bounding box around face
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            
            # ===================== EYE DETECTION =====================
            
            # Detect eyes in face region
            eyes, roi = detect_eyes_in_roi(frame, face, eye_cascade)
            eye_count = len(eyes)
            
            # Draw blue circles around detected eyes
            for (ex, ey, ew, eh) in eyes:
                cv2.rectangle(roi, (ex, ey), (ex + ew, ey + eh), (255, 0, 0), 2)
            
            # ===================== DROWSINESS DETECTION =====================
            
            # If no eyes detected, person is drowsy
            if eye_count < 2:
                drowsy = True
                drowsy_frame_count += 1
                
                # Trigger alarm if drowsy for too many frames
                if drowsy_frame_count >= FRAME_LIMIT:
                    if not alarm_playing:
                        play_alarm()
                        alarm_playing = True
                        print(f"🚨 ALARM TRIGGERED at frame {frame_count}!")
            else:
                drowsy_frame_count = 0
                alarm_playing = False
        
        # ===================== METRICS DISPLAY =====================
        
        # Draw on-screen metrics and alerts
        draw_metrics(frame, eye_count, drowsy, fps, drowsy_frame_count)
        
        # ===================== FPS CALCULATION =====================
        
        frame_count += 1
        current_time = time.time()
        elapsed_time = current_time - prev_time
        
        if elapsed_time >= 1.0:
            fps = frame_count / elapsed_time
            frame_count = 0
            prev_time = current_time
        
        # ===================== DISPLAY FRAME =====================
        
        # Show the processed frame
        cv2.imshow("Drowsiness Detector", frame)
        
        # Handle keyboard input
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == ord('Q') or key == 27:  # Q or ESC
            print("\n✅ Exiting application...")
            break
    
    # Release resources
    cap.release()
    cv2.destroyAllWindows()
    
    print("Application closed successfully!")


if __name__ == "__main__":
    main()
