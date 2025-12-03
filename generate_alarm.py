"""
Script to generate a simple alarm sound (alarm.wav) if needed.
Run this once to create the alarm sound file, or use any existing .wav file.
"""

import numpy as np
from scipy.io import wavfile
import os

def generate_alarm_sound(output_file="alarm.wav", duration=2):
    """
    Generate a simple alarm beep sound.
    
    Args:
        output_file: Output WAV filename
        duration: Duration in seconds
    """
    # Audio parameters
    sample_rate = 44100  # 44.1 kHz
    frequency = 1000  # 1000 Hz tone
    
    # Generate time array
    t = np.linspace(0, duration, int(sample_rate * duration), False)
    
    # Generate sine wave with frequency modulation (increasing pitch)
    wave = np.sin(2 * np.pi * frequency * t)
    
    # Add some modulation for alarm-like sound
    modulation = 0.3 + 0.7 * np.sin(2 * np.pi * 2 * t)  # 2 Hz modulation
    wave = wave * modulation
    
    # Normalize to 16-bit range
    wave = (wave * 32767).astype(np.int16)
    
    # Write to WAV file
    wavfile.write(output_file, sample_rate, wave)
    print(f"✅ Alarm sound generated: {output_file}")
    print(f"   Duration: {duration} seconds")
    print(f"   Sample rate: {sample_rate} Hz")
    print(f"   Frequency: {frequency} Hz")


if __name__ == "__main__":
    # Check if alarm.wav already exists
    if os.path.exists("alarm.wav"):
        print("⚠️  alarm.wav already exists!")
        response = input("Do you want to regenerate it? (y/n): ").lower()
        if response != 'y':
            print("Skipping generation.")
            exit()
    
    # Generate alarm sound
    generate_alarm_sound(duration=2)
