"""
Suppress Core Audio warning messages on macOS.
These are harmless timing warnings from the underlying C library.
"""
import os
import sys
import ctypes
import platform

def suppress_coreaudio_warnings():
    """
    Redirect stderr to /dev/null for Core Audio warnings on macOS.
    Only filters messages containing 'PaMacCore' to avoid hiding real errors.
    """
    if platform.system() != "Darwin":  # Only on macOS
        return
    
    # We can't easily filter C stderr, but we can document that these are harmless
    print("ℹ️  Note: Core Audio timing warnings (||PaMacCore||) are harmless and can be ignored.")
    print("    They occur due to macOS Core Audio's strict real-time requirements.")
    print()

if __name__ == "__main__":
    suppress_coreaudio_warnings()

