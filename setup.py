"""
Setup script for Drowsiness Detector Python project.
Installs dependencies and generates alarm sound.
Run this once after downloading the project.
"""

import subprocess
import sys
import os

def run_command(command, description):
    """Run a shell command and report status."""
    print(f"\n{'='*60}")
    print(f"📍 {description}")
    print(f"{'='*60}")
    print(f"Running: {command}\n")
    
    result = subprocess.run(command, shell=True)
    
    if result.returncode == 0:
        print(f"✅ {description} completed successfully!")
        return True
    else:
        print(f"❌ {description} failed!")
        return False


def main():
    """Main setup function."""
    
    print(f"""
╔══════════════════════════════════════════════════════════════════════╗
║                  Drowsiness Detector - Setup Script                 ║
║                                                                      ║
║  This script will:                                                   ║
║  1. Check Python version (requires 3.10+)                           ║
║  2. Install required dependencies from requirements.txt             ║
║  3. Generate alarm.wav sound file                                   ║
╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    # ===================== CHECK PYTHON VERSION =====================
    
    python_version = sys.version_info
    print(f"🐍 Python Version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 10):
        print(f"❌ ERROR: Python 3.10+ required, but you have {python_version.major}.{python_version.minor}")
        print("Please upgrade Python from https://www.python.org/downloads/")
        return False
    
    print("✅ Python version is compatible!\n")
    
    # ===================== INSTALL DEPENDENCIES =====================
    
    # Try to upgrade pip first
    run_command(f"{sys.executable} -m pip install --upgrade pip", "Upgrading pip")
    
    # Install dependencies from requirements.txt
    if not os.path.exists("requirements.txt"):
        print("❌ ERROR: requirements.txt not found!")
        return False
    
    if not run_command(f"{sys.executable} -m pip install -r requirements.txt", 
                       "Installing dependencies"):
        return False
    
    # ===================== GENERATE ALARM SOUND =====================
    
    print(f"\n{'='*60}")
    print("📍 Generating alarm sound")
    print(f"{'='*60}\n")
    
    try:
        # Check if alarm.wav exists
        if os.path.exists("alarm.wav"):
            print("✅ alarm.wav already exists!")
        else:
            # Generate alarm sound
            from scipy.io import wavfile
            import numpy as np
            
            print("Generating alarm.wav...")
            sample_rate = 44100
            frequency = 1000
            duration = 2
            
            t = np.linspace(0, duration, int(sample_rate * duration), False)
            wave = np.sin(2 * np.pi * frequency * t)
            modulation = 0.3 + 0.7 * np.sin(2 * np.pi * 2 * t)
            wave = wave * modulation
            wave = (wave * 32767).astype(np.int16)
            
            wavfile.write("alarm.wav", sample_rate, wave)
            print("✅ alarm.wav generated successfully!")
    
    except Exception as e:
        print(f"⚠️  Could not generate alarm.wav: {e}")
        print("   The application will use system beep instead.")
    
    # ===================== SETUP COMPLETE =====================
    
    print(f"""
╔══════════════════════════════════════════════════════════════════════╗
║                    ✅ Setup Completed Successfully!                 ║
├══════════════════════════════════════════════════════════════════════┤
║                                                                      ║
║  To run the Drowsiness Detector:                                    ║
║  ➜ python main.py                                                   ║
║                                                                      ║
║  Controls:                                                           ║
║  • Q or ESC - Exit the application                                  ║
║                                                                      ║
║  Configuration (in main.py):                                        ║
║  • EAR_THRESHOLD = 0.2       (eye closure threshold)                ║
║  • MAR_THRESHOLD = 0.5       (yawning threshold)                    ║
║  • FRAME_LIMIT = 15          (frames before alarm)                  ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
