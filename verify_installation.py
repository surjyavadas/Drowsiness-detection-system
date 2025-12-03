"""
Verification script to test if all dependencies are correctly installed.
Run this before running main.py to ensure everything is set up.
"""

import sys
import importlib

def check_module(module_name, display_name):
    """Check if a module is installed."""
    try:
        module = importlib.import_module(module_name)
        version = getattr(module, '__version__', 'Unknown')
        print(f"✅ {display_name:30} - Installed (v{version})")
        return True
    except ImportError:
        print(f"❌ {display_name:30} - NOT INSTALLED")
        return False


def main():
    """Main verification function."""
    
    print(f"""
╔══════════════════════════════════════════════════════════════════════╗
║            DROWSINESS DETECTOR - DEPENDENCY VERIFICATION            ║
╚══════════════════════════════════════════════════════════════════════╝
    """)
    
    # ===================== PYTHON VERSION =====================
    
    python_version = sys.version_info
    print(f"Python Version: {python_version.major}.{python_version.minor}.{python_version.micro}")
    
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 10):
        print(f"⚠️  WARNING: Python 3.10+ is recommended (you have {python_version.major}.{python_version.minor})")
    else:
        print("✅ Python version is compatible!\n")
    
    # ===================== CHECK DEPENDENCIES =====================
    
    print(f"{'Checking Dependencies':^70}\n")
    
    required_modules = [
        ('cv2', 'OpenCV (cv2)'),
        ('mediapipe', 'MediaPipe'),
        ('numpy', 'NumPy'),
        ('scipy', 'SciPy'),
        ('playsound', 'playsound'),
    ]
    
    all_installed = True
    for module_name, display_name in required_modules:
        if not check_module(module_name, display_name):
            all_installed = False
    
    # ===================== FILE CHECKS =====================
    
    print(f"\n{'Checking Project Files':^70}\n")
    
    import os
    
    required_files = [
        'main.py',
        'utils.py',
        'requirements.txt',
        'README.md',
    ]
    
    all_files_exist = True
    for filename in required_files:
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            print(f"✅ {filename:30} - Found ({size} bytes)")
        else:
            print(f"❌ {filename:30} - NOT FOUND")
            all_files_exist = False
    
    # ===================== OPTIONAL FILES =====================
    
    print(f"\n{'Optional Files':^70}\n")
    
    optional_files = [
        'alarm.wav',
        'SETUP_WINDOWS.bat',
    ]
    
    for filename in optional_files:
        if os.path.exists(filename):
            size = os.path.getsize(filename)
            print(f"✅ {filename:30} - Found ({size} bytes)")
        else:
            print(f"⚠️  {filename:30} - Not found (will generate on startup)")
    
    # ===================== RESULTS =====================
    
    print(f"\n{'='*70}")
    
    if all_installed and all_files_exist:
        print("""
╔══════════════════════════════════════════════════════════════════════╗
║                ✅ ALL CHECKS PASSED! READY TO RUN!                  ║
├══════════════════════════════════════════════════════════════════════┤
║                                                                      ║
║  To start the Drowsiness Detector:                                  ║
║  ➜ python main.py                                                   ║
║                                                                      ║
║  Controls:                                                           ║
║  • Q or ESC - Exit the application                                  ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
        """)
        return True
    else:
        print("""
╔══════════════════════════════════════════════════════════════════════╗
║              ⚠️  SOME ISSUES DETECTED - PLEASE FIX                   ║
├══════════════════════════════════════════════════════════════════════┤
║                                                                      ║
║  To fix missing dependencies:                                       ║
║  ➜ pip install -r requirements.txt                                  ║
║                                                                      ║
║  To generate missing files:                                         ║
║  ➜ python setup.py                                                  ║
║                                                                      ║
║  Or run the Windows batch script:                                   ║
║  ➜ SETUP_WINDOWS.bat                                                ║
║                                                                      ║
╚══════════════════════════════════════════════════════════════════════╝
        """)
        return False


if __name__ == "__main__":
    success = main()
    
    input("\nPress Enter to close this window...")
    sys.exit(0 if success else 1)
