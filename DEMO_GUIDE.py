"""
DROWSINESS DETECTOR - DEMO AND TESTING GUIDE
═════════════════════════════════════════════════════════════════════════

This guide helps you test and demonstrate the drowsiness detector.
"""

DEMO_SCENARIOS = {
    "1. Test Eye Detection": {
        "instructions": [
            "1. Start: python main.py",
            "2. Position face in front of camera",
            "3. Watch the green bounding box track your face",
            "4. SLOW blink and watch EAR value drop below 0.2",
            "5. Observe how fast it recovers when eyes open",
            "",
            "Expected Behavior:",
            "  • EAR stays around 0.4-0.5 with eyes open",
            "  • EAR drops to 0.1-0.2 when eyes closed/blink",
            "  • Text color GREEN when EAR > 0.2 (safe)",
            "  • Text color RED when EAR < 0.2 (drowsy)",
        ],
        "duration": "~1 minute"
    },
    
    "2. Test Yawn Detection": {
        "instructions": [
            "1. Start: python main.py",
            "2. Position face in front of camera",
            "3. Make a WIDE YAWN and keep mouth open",
            "4. Watch the MAR value increase above 0.5",
            "5. Close mouth and watch it decrease",
            "",
            "Expected Behavior:",
            "  • MAR stays around 0.2-0.35 with mouth closed",
            "  • MAR jumps to 0.6+ when yawning",
            "  • Text color GREEN when MAR < 0.5 (safe)",
            "  • Text color RED when MAR > 0.5 (yawning)",
        ],
        "duration": "~1 minute"
    },
    
    "3. Test Head Pose Tracking": {
        "instructions": [
            "1. Start: python main.py",
            "2. Keep face centered in frame",
            "3. SLOWLY turn head left/right",
            "   → Watch YAW angle change (-90° to +90°)",
            "4. SLOWLY tilt head up/down",
            "   → Watch PITCH angle change (-90° to +90°)",
            "5. SLOWLY tilt head side-to-side",
            "   → Watch ROLL angle change (-45° to +45°)",
            "6. Watch the blue/green/red direction lines rotate",
            "",
            "Expected Behavior:",
            "  • All angles update smoothly and continuously",
            "  • Lines move in same direction as head",
            "  • Yellow dot stays at nose position",
        ],
        "duration": "~2 minutes"
    },
    
    "4. Test Drowsiness Detection": {
        "instructions": [
            "1. Start: python main.py",
            "2. Position face in comfortable position",
            "3. KEEP EYES MOSTLY CLOSED for 15+ frames",
            "4. Watch frame counter increment",
            "5. After ~15 frames, alarm should trigger",
            "   → Red 'EYES CLOSED!' message appears",
            "   → Beeping sound plays",
            "   → Console shows: '🚨 ALARM TRIGGERED!'",
            "6. Open eyes and watch alarm stop immediately",
            "",
            "Expected Behavior:",
            "  • Drowsy counter resets to 0 when eyes open",
            "  • Alarm stops immediately",
            "  • Fresh alert on next drowsiness detection",
        ],
        "duration": "~2 minutes"
    },
    
    "5. Test Yawn Detection Alarm": {
        "instructions": [
            "1. Start: python main.py",
            "2. CONTINUOUSLY YAWN for 15+ frames",
            "3. Watch frame counter increment",
            "4. After ~15 frames, alarm should trigger",
            "   → Red 'YAWNING!' message appears",
            "   → Beeping sound plays",
            "5. Close mouth fully and watch alarm stop",
            "",
            "Expected Behavior:",
            "  • Different behavior from eye detection",
            "  • Alarm resets only when mouth completely closes",
        ],
        "duration": "~1 minute"
    },
    
    "6. Test FPS Counter": {
        "instructions": [
            "1. Start: python main.py",
            "2. Look at top-right corner where FPS is shown",
            "3. Watch FPS value update every second",
            "",
            "Expected Behavior:",
            "  • FPS counter shows frames per second",
            "  • Modern laptop: 25-35 FPS",
            "  • High-end desktop: 30-60 FPS",
            "  • Lower values (5-15 FPS) = slow system",
        ],
        "duration": "~30 seconds"
    },
    
    "7. Test Facial Landmarks": {
        "instructions": [
            "1. Start: python main.py",
            "2. Look at your face in the window",
            "3. You should see 468 red dots covering your face:",
            "   • Eye region: Dense cluster of dots",
            "   • Mouth region: Dense cluster of dots",
            "   • Nose: Tight cluster",
            "   • Jawline: Chain of dots",
            "   • Eyebrows: Line of dots",
            "4. Move your face and watch dots track precisely",
            "",
            "Expected Behavior:",
            "  • All 468 landmarks should be visible",
            "  • Landmarks track face movement smoothly",
            "  • No visible lag or delay",
        ],
        "duration": "~1 minute"
    },
    
    "8. Stress Test (Performance)": {
        "instructions": [
            "1. Start: python main.py",
            "2. Move face around quickly",
            "3. Perform rapid blinks",
            "4. Make exaggerated facial expressions",
            "5. Rotate head fast",
            "6. Watch for:",
            "   • FPS drops (normal)",
            "   • Landmarks staying tracked (good)",
            "   • Smooth video playback (check)",
            "",
            "Expected Behavior:",
            "  • FPS may drop 5-10% under stress",
            "  • Landmarks should remain tracked",
            "  • No crashes or freezes",
        ],
        "duration": "~2 minutes"
    },
}


CONFIGURATION_TESTS = {
    "Test Sensitivity (Eyes)": {
        "steps": [
            "1. Edit main.py, find: EAR_THRESHOLD = 0.2",
            "2. Change to: EAR_THRESHOLD = 0.15 (more sensitive)",
            "3. Run: python main.py",
            "4. Close eyes slightly - alarm should trigger faster",
            "5. Repeat with EAR_THRESHOLD = 0.3 (less sensitive)",
            "",
            "Expected Behavior:",
            "  • Lower threshold = triggers with less closed eye",
            "  • Higher threshold = requires more closed eye",
        ]
    },
    
    "Test Sensitivity (Mouth)": {
        "steps": [
            "1. Edit main.py, find: MAR_THRESHOLD = 0.5",
            "2. Change to: MAR_THRESHOLD = 0.4 (more sensitive)",
            "3. Run: python main.py",
            "4. Slightly open mouth - alarm should trigger faster",
            "5. Repeat with MAR_THRESHOLD = 0.6 (less sensitive)",
            "",
            "Expected Behavior:",
            "  • Lower threshold = triggers with less open mouth",
            "  • Higher threshold = requires more open mouth",
        ]
    },
    
    "Test Alarm Delay": {
        "steps": [
            "1. Edit main.py, find: FRAME_LIMIT = 15",
            "2. Change to: FRAME_LIMIT = 5 (faster alarm)",
            "3. Run: python main.py",
            "4. Close eyes - alarm triggers after ~5 frames (~0.17 sec)",
            "5. Repeat with FRAME_LIMIT = 30 (slower alarm)",
            "",
            "Expected Behavior:",
            "  • Lower = alarm triggers faster",
            "  • Higher = alarm triggers slower",
        ]
    },
    
    "Test Resolution": {
        "steps": [
            "1. Edit main.py, find: FRAME_WIDTH = 1280",
            "2. Change to: FRAME_WIDTH = 640",
            "3. Also change: FRAME_HEIGHT = 360",
            "4. Run: python main.py",
            "5. Watch FPS - should be higher with lower resolution",
            "",
            "Expected Behavior:",
            "  • Lower resolution = higher FPS",
            "  • Higher resolution = lower FPS",
        ]
    },
}


def run_demo():
    """
    Interactive demo runner.
    """
    print("""
╔════════════════════════════════════════════════════════════════════════╗
║           DROWSINESS DETECTOR - INTERACTIVE DEMO GUIDE                ║
╚════════════════════════════════════════════════════════════════════════╝

Choose a demo scenario to test the drowsiness detector:
    """)
    
    # List scenarios
    for i, (title, details) in enumerate(DEMO_SCENARIOS.items(), 1):
        print(f"{title}")
        print(f"  Duration: {details['duration']}\n")
    
    print(f"""
CONFIGURATION TESTS:
    """)
    
    for i, (title, details) in enumerate(CONFIGURATION_TESTS.items(), 1):
        print(f"  {i}. {title}\n")
    
    print(f"""
═══════════════════════════════════════════════════════════════════════════

QUICK DEMO SCRIPT (No config changes):
  1. python main.py
  2. Blink slowly 5 times (test eye tracking)
  3. Make big yawns 3 times (test yawn tracking)
  4. Turn head left/right slowly (test head pose)
  5. Keep eyes closed for 15 frames (trigger alarm)
  6. Press Q to exit

═══════════════════════════════════════════════════════════════════════════

DETAILED DEMO WITH CHANGES:
  
  Step 1: Test Current Settings
    python main.py
    [Follow Scenario 4: Test Drowsiness Detection]
    Press Q to exit
  
  Step 2: Increase Sensitivity
    Edit main.py:
      EAR_THRESHOLD = 0.15  (instead of 0.2)
      FRAME_LIMIT = 10      (instead of 15)
    python main.py
    [Notice alarm triggers faster]
    Press Q to exit
  
  Step 3: Reset to Defaults
    Edit main.py back to original values
    python main.py

═══════════════════════════════════════════════════════════════════════════

TROUBLESHOOTING DURING DEMO:

If face not detected:
  • Better lighting needed
  • Move closer to camera (30-60cm away)
  • Face camera directly
  • Check camera is working with other apps

If metrics not updating:
  • Wait a moment for MediaPipe to process
  • Ensure face is clearly visible
  • Try different position/angle

If alarm not triggering:
  • Ensure drowsy state lasts 15+ frames
  • Check FRAME_LIMIT value in main.py
  • Verify thresholds with EAR/MAR values shown

═══════════════════════════════════════════════════════════════════════════

NEXT STEPS:
  1. Run complete demo (all 8 scenarios)
  2. Test configuration changes
  3. Customize thresholds for your needs
  4. Deploy in your application

═══════════════════════════════════════════════════════════════════════════
    """)


if __name__ == "__main__":
    run_demo()
    
    input("\nPress Enter to close...")
