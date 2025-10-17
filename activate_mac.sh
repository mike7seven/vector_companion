#!/bin/bash

# Vector Companion Mac Activation Script
# This script activates the virtual environment and runs the main application

echo "Starting Vector Companion..."

# Navigate to the project directory
cd "$(dirname "$0")"

# Check if BlackHole is installed
if ! system_profiler SPAudioDataType | grep -q "BlackHole"; then
    echo "⚠️  BlackHole not detected. Please install it first:"
    echo "   Option 1: brew install --cask blackhole-2ch (requires sudo)"
    echo "   Option 2: Download from https://existential.audio/blackhole/"
    echo ""
    echo "   Note: BlackHole installation requires admin privileges for audio drivers."
    echo "   After installation, reboot your Mac and run this script again."
    exit 1
fi

# Activate the virtual environment
source vector_companion_env/bin/activate

# Set environment variables for Ollama optimization
export OLLAMA_FLASH_ATTENTION=1
export OLLAMA_KV_CACHE_TYPE=q8_0
export OLLAMA_MAX_LOADED_MODELS=2
export OLLAMA_MAX_QUEUE_MODELS=3

# Suppress PortAudio/Core Audio warning messages (they're harmless but noisy)
export PA_ALSA_PLUGHW=1
export PYTHONWARNINGS="ignore"

# Check if Ollama is running
if ! pgrep -x "ollama" > /dev/null; then
    echo "Starting Ollama service..."
    brew services start ollama
    sleep 2
fi

# Microphone selection
echo ""
echo "🎤 Microphone Selection"
echo "======================"
echo "Vector Companion needs to select a microphone for voice input."
echo ""

# Check if microphone configuration exists
if [ -f "microphone_config.json" ]; then
    echo "📋 Found saved microphone configuration."
    echo "   You can skip microphone selection if you want to use the saved configuration."
    echo ""
    read -p "Skip microphone selection and use saved configuration? (y/n): " skip_selection
    if [ "$skip_selection" = "y" ] || [ "$skip_selection" = "Y" ]; then
        echo "✅ Using saved microphone configuration."
    else
        echo "🔧 Running microphone selection..."
        python config/microphone_selector.py
    fi
else
    echo "🔧 No saved microphone configuration found."
    echo "   Let's set up your microphone now."
    echo ""
    python config/microphone_selector.py
fi

# Ensure main.py uses the Mac-specific config
echo ""
echo "🔧 Configuring for macOS..."
if grep -q "import config.config as config" main.py; then
    # Create a backup if it doesn't exist
    if [ ! -f "main.py.backup" ]; then
        cp main.py main.py.backup
        echo "📦 Created backup: main.py.backup"
    fi
    # Replace the import line to use config_mac
    sed -i '' 's/import config\.config as config/import config.config_mac as config/' main.py
    echo "✅ Configured to use macOS-optimized settings (config_mac.py)"
elif grep -q "import config.config_mac as config" main.py; then
    echo "✅ Already configured for macOS (config_mac.py)"
else
    echo "⚠️  Could not find config import in main.py"
fi

# Run the main application
echo ""
echo "Launching Vector Companion..."
python main.py
