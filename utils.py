"""
Utility functions for drowsiness detection.
Includes EAR (Eye Aspect Ratio), MAR (Mouth Aspect Ratio),
and head pose estimation calculations.
"""

import numpy as np
from scipy.spatial import distance


def eye_aspect_ratio(eye_landmarks):
    """
    Calculate the Eye Aspect Ratio (EAR) to determine if eyes are closed.
    
    EAR formula:
    EAR = ||p2 - p6|| + ||p3 - p5|| / 2 * ||p1 - p4||
    
    Where p1-p6 are eye corner and edge points.
    Lower EAR indicates closed/drowsy eyes.
    
    Args:
        eye_landmarks: Array of 6 (x, y) coordinates for eye landmarks
        
    Returns:
        float: EAR value (typically 0.0 to 1.0)
    """
    # Calculate vertical distances (top to bottom)
    vertical_1 = distance.euclidean(eye_landmarks[1], eye_landmarks[5])
    vertical_2 = distance.euclidean(eye_landmarks[2], eye_landmarks[4])
    
    # Calculate horizontal distance (left to right)
    horizontal = distance.euclidean(eye_landmarks[0], eye_landmarks[3])
    
    # Calculate EAR
    ear = (vertical_1 + vertical_2) / (2.0 * horizontal)
    
    return ear


def mouth_aspect_ratio(mouth_landmarks):
    """
    Calculate the Mouth Aspect Ratio (MAR) to detect yawning.
    
    MAR = ||p2 - p8|| + ||p3 - p7|| / ||p1 - p5||
    
    Where p1-p8 are mouth corner and edge points.
    Higher MAR indicates mouth is open (yawning).
    
    Args:
        mouth_landmarks: Array of 20 (x, y) coordinates for mouth landmarks
        
    Returns:
        float: MAR value (typically 0.0 to 1.0)
    """
    # Calculate vertical distances (top to bottom)
    vertical_1 = distance.euclidean(mouth_landmarks[2], mouth_landmarks[10])
    vertical_2 = distance.euclidean(mouth_landmarks[4], mouth_landmarks[8])
    
    # Calculate horizontal distance (left to right)
    horizontal = distance.euclidean(mouth_landmarks[0], mouth_landmarks[6])
    
    # Prevent division by zero
    if horizontal == 0:
        return 0
    
    # Calculate MAR
    mar = (vertical_1 + vertical_2) / (2.0 * horizontal)
    
    return mar


def estimate_head_pose(face_landmarks):
    """
    Estimate head pose (rotation angles) using facial landmarks.
    Uses 6 key landmarks: nose tip, chin, left/right eye, left/right mouth corners.
    
    Args:
        face_landmarks: MediaPipe face landmarks (468 points)
        
    Returns:
        tuple: (pitch, yaw, roll) angles in degrees
    """
    # Define key facial points for pose estimation
    # These are MediaPipe face mesh landmark indices
    NOSE_TIP = 4
    CHIN = 152
    LEFT_EYE = 159
    RIGHT_EYE = 386
    LEFT_MOUTH = 61
    RIGHT_MOUTH = 291
    
    # Extract coordinates
    nose = np.array([face_landmarks[NOSE_TIP].x, face_landmarks[NOSE_TIP].y])
    chin = np.array([face_landmarks[CHIN].x, face_landmarks[CHIN].y])
    left_eye = np.array([face_landmarks[LEFT_EYE].x, face_landmarks[LEFT_EYE].y])
    right_eye = np.array([face_landmarks[RIGHT_EYE].x, face_landmarks[RIGHT_EYE].y])
    left_mouth = np.array([face_landmarks[LEFT_MOUTH].x, face_landmarks[LEFT_MOUTH].y])
    right_mouth = np.array([face_landmarks[RIGHT_MOUTH].x, face_landmarks[RIGHT_MOUTH].y])
    
    # Calculate vectors for pose estimation
    # Yaw (head rotation left/right)
    eye_center = (left_eye + right_eye) / 2
    mouth_center = (left_mouth + right_mouth) / 2
    yaw_vector = eye_center - mouth_center
    yaw = np.arctan2(yaw_vector[0], yaw_vector[1]) * 180 / np.pi
    
    # Pitch (head tilt up/down)
    pitch_vector = nose - chin
    pitch = np.arctan2(pitch_vector[1], pitch_vector[0]) * 180 / np.pi - 90
    
    # Roll (head tilt side-to-side)
    roll_vector = right_eye - left_eye
    roll = np.arctan2(roll_vector[1], roll_vector[0]) * 180 / np.pi
    
    return pitch, yaw, roll


def get_eye_landmarks(face_landmarks):
    """
    Extract eye landmarks from face mesh.
    Returns landmarks for left and right eyes.
    
    Args:
        face_landmarks: MediaPipe face landmarks (468 points)
        
    Returns:
        tuple: (left_eye_landmarks, right_eye_landmarks) as numpy arrays
    """
    # MediaPipe eye landmark indices
    LEFT_EYE_INDICES = [362, 385, 387, 263, 373, 380]
    RIGHT_EYE_INDICES = [33, 160, 158, 133, 153, 144]
    
    left_eye = np.array([[face_landmarks[i].x, face_landmarks[i].y] for i in LEFT_EYE_INDICES])
    right_eye = np.array([[face_landmarks[i].x, face_landmarks[i].y] for i in RIGHT_EYE_INDICES])
    
    return left_eye, right_eye


def get_mouth_landmarks(face_landmarks):
    """
    Extract mouth landmarks from face mesh for yawn detection.
    
    Args:
        face_landmarks: MediaPipe face landmarks (468 points)
        
    Returns:
        numpy.ndarray: Mouth landmarks
    """
    # MediaPipe mouth landmark indices
    MOUTH_INDICES = [61, 146, 91, 181, 84, 17, 314, 405, 321, 375, 291, 409, 270, 269, 306, 292, 432, 430, 436, 426]
    
    mouth = np.array([[face_landmarks[i].x, face_landmarks[i].y] for i in MOUTH_INDICES])
    
    return mouth


def is_drowsy(ear, mar, ear_threshold=0.2, mar_threshold=0.5):
    """
    Determine if person is drowsy based on EAR and MAR values.
    
    Args:
        ear: Eye Aspect Ratio value
        mar: Mouth Aspect Ratio value
        ear_threshold: Threshold for detecting closed eyes
        mar_threshold: Threshold for detecting yawning
        
    Returns:
        bool: True if drowsy, False otherwise
    """
    # Eyes closed OR mouth open (yawning)
    return ear < ear_threshold or mar > mar_threshold
