#!/bin/bash

# Audio Setup Fix for Vector Companion
# This script helps configure the correct audio devices

echo "🔧 Vector Companion Audio Setup Fix"
echo "=================================="

# Check current audio configuration
echo "Current audio devices:"
python -c "import sounddevice as sd; print(sd.query_devices())"

echo ""
echo "⚠️  ISSUE DETECTED: BlackHole is set as input device"
echo "   Vector Companion needs a physical microphone for recording."
echo ""

echo "🔧 SOLUTION: Configure Audio Devices"
echo "===================================="
echo ""
echo "1. Open System Preferences > Sound"
echo "2. Set INPUT to: MacBook Pro Microphone (or your preferred mic)"
echo "3. Set OUTPUT to: BlackHole 2ch"
echo ""
echo "This allows:"
echo "  • Microphone → Vector Companion (for voice input)"
echo "  • Vector Companion → BlackHole → Speakers (for audio output)"
echo ""

# Check if we can detect the correct devices
echo "🔍 Checking available devices..."
python -c "
import sounddevice as sd
devices = sd.query_devices()
print('\\nRecommended configuration:')
for i, device in enumerate(devices):
    if 'Microphone' in device['name'] and device['max_input_channels'] > 0:
        print(f'  INPUT: Device {i} - {device[\"name\"]}')
    elif 'BlackHole' in device['name'] and device['max_output_channels'] > 0:
        print(f'  OUTPUT: Device {i} - {device[\"name\"]}')
"

echo ""
echo "After configuring System Preferences, run: ./activate_mac.sh"
