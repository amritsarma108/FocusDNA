"""
Test script to verify FocusDNA upgrades are working correctly.
This adds multiple entries and tests the weekly summary feature.
"""

import subprocess
import sys

def run_focusdna(study, coding, sleep, mood, distractions):
    """Run the focus tracker with given inputs."""
    inputs = f"{study}\n{coding}\n{sleep}\n{mood}\n{distractions}\n"
    
    process = subprocess.Popen(
        [sys.executable, "focus_tracker.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    stdout, stderr = process.communicate(input=inputs)
    print(stdout)
    if stderr:
        print("STDERR:", stderr)

if __name__ == "__main__":
    print("🧬 FocusDNA Upgrade Test\n")
    print("=" * 50)
    print("TEST 1: First entry (not enough data message expected)")
    print("=" * 50)
    run_focusdna(5, 4, 8, 8, 2)
    
    print("\n" + "=" * 50)
    print("TEST 2: Second entry (weekly summary should appear)")
    print("=" * 50)
    run_focusdna(4, 3, 7, 7, 3)
    
    print("\n" + "=" * 50)
    print("TEST 3: Third entry (more accurate average)")
    print("=" * 50)
    run_focusdna(6, 5, 9, 9, 1)
    
    print("\n✅ All tests completed!")
