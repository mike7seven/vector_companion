# Vector Companion - Mac Setup Guide

## Overview
This guide will help you set up Vector Companion on macOS. The setup includes Python environment, dependencies, Ollama models, and audio configuration.

## Prerequisites
- macOS 10.15 or later
- Homebrew installed
- At least 8GB RAM (16GB recommended)
- 10GB free disk space
- **Admin privileges** (required for BlackHole audio driver installation)

## ⚠️ Security Notice
**This application requires sudo privileges and screen recording permissions** for the following components:
- **BlackHole Audio Driver**: Installs system-level audio drivers for audio loopback functionality
- **System Audio Access**: Required for real-time audio processing and monitoring
- **Screen Recording Permission**: Required for image processing and visual analysis features

**Why sudo is needed:**
- BlackHole installs kernel extensions for audio routing
- System audio drivers require elevated privileges
- macOS security model requires admin approval for audio system modifications

**Why screen recording permission is needed:**
- Vector Companion analyzes visual content from your screen
- Required for image processing and visual context features
- Terminal application needs explicit permission

**Security considerations:**
- BlackHole is a trusted, open-source audio tool
- Installation is a one-time process
- No ongoing sudo requirements after initial setup
- Screen recording permission is granted only to Terminal application

## Setup Steps

### 1. Install BlackHole (Audio Loopback)
**⚠️ IMPORTANT**: BlackHole requires **sudo privileges** and a reboot after installation.

#### Option A: Using Homebrew (Recommended)
```bash
brew install --cask blackhole-2ch
```
**Note**: This command may prompt for your admin password to install system audio drivers.

#### Option B: Manual Installation
1. Download BlackHole from: https://existential.audio/blackhole/
2. Install the `.pkg` file (requires admin password)

#### After Installation (Both Options)
1. **Reboot your Mac** after installation
2. After reboot, go to System Preferences > Sound > Output and select "BlackHole 2ch"

### 2. Grant Screen Recording Permission
**⚠️ IMPORTANT**: Vector Companion requires screen recording permission for visual analysis features.

#### Steps to Grant Permission:
1. **Open System Settings** (or System Preferences on older macOS)
2. Navigate to **Privacy & Security** > **Screen & System Audio Recording**
3. **Enable Terminal**: Toggle the switch next to "Terminal" to allow screen recording
4. **Restart Terminal**: Close and reopen Terminal for the permission to take effect

#### What This Permission Enables:
- Visual content analysis from your screen
- Image processing and context understanding
- Enhanced AI capabilities with visual input

**Note**: This permission is only granted to the Terminal application and is required for Vector Companion's visual features to work properly.

### 3. Environment Setup
The Python environment and dependencies are already installed. The virtual environment is located at:
```
/Users/michaelweihrouch/Local/Projects/Vector Companion/vector_companion-main/vector_companion_env/
```

### 4. Ollama Models
The following models are installed and ready:
- `llama3.2:3b` - Main language model (2GB)
- Additional models can be installed as needed

### 5. Configuration
A Mac-compatible configuration file has been created at:
```
config/config_mac.py
```

Key changes for Mac:
- CUDA disabled (uses MPS/CPU)
- Smaller models for better performance
- Fixed file paths for macOS
- Optimized context lengths

### 6. Running Vector Companion

#### Option 1: Using the Activation Script (Recommended)
```bash
cd "/Users/michaelweihrouch/Local/Projects/Vector Companion/vector_companion-main"
./activate_mac.sh
```

**🎤 Microphone Selection**: The activation script will now prompt you to select your preferred microphone. You can:
- Choose from a list of available microphones
- Save your selection as the default for future runs
- Skip selection if you have a saved configuration

#### Option 2: Manual Activation
```bash
cd "/Users/michaelweihrouch/Local/Projects/Vector Companion/vector_companion-main"
source vector_companion_env/bin/activate
export OLLAMA_FLASH_ATTENTION=1
export OLLAMA_KV_CACHE_TYPE=q8_0
export OLLAMA_MAX_LOADED_MODELS=2
export OLLAMA_MAX_QUEUE_MODELS=3
python main.py
```

**Note**: Manual activation will use the default microphone detection. For microphone selection, use the activation script.

## Audio Setup

### Configure Audio Devices
**⚠️ IMPORTANT**: Proper audio configuration is essential for Vector Companion to work.

#### Step 1: Set Input Device (Microphone)
1. Go to **System Preferences > Sound > Input**
2. Select **MacBook Pro Microphone** (or your preferred physical microphone)
3. **DO NOT** select BlackHole as input device
4. Test the input level

#### Step 2: Set Output Device (BlackHole)
1. Go to **System Preferences > Sound > Output**
2. Select **BlackHole 2ch**
3. This routes audio from Vector Companion to your speakers

#### Step 3: Create Multi-Output Device (Optional)
1. Open **Audio MIDI Setup** (Applications > Utilities > Audio MIDI Setup)
2. Create a Multi-Output Device:
   - Click the "+" button and select "Create Multi-Output Device"
   - Check both "Built-in Output" and "BlackHole 2ch"
3. Set this as your system output device

### Audio Configuration Summary
- **Input**: Physical microphone (MacBook Pro Microphone)
- **Output**: BlackHole 2ch
- **Purpose**: Microphone → Vector Companion → BlackHole → Speakers

## Troubleshooting

### Common Issues

1. **"Could not find a suitable microphone input device"**
   - **Root Cause**: BlackHole is set as input device instead of physical microphone
   - **Solution**: 
     ```bash
     ./fix_audio_setup.sh
     ```
   - **Manual Fix**: System Preferences > Sound > Input → Select "MacBook Pro Microphone"
   - **Verify**: System Preferences > Sound > Output → Select "BlackHole 2ch"

2. **"BlackHole not found"**
   - Install BlackHole: `brew install --cask blackhole-2ch` (requires sudo)
   - Ensure you've rebooted after installation
   - Check System Preferences > Sound > Output
   - **Note**: Installation will prompt for admin password

3. **"Ollama connection failed"**
   - Start Ollama: `brew services start ollama`
   - Check if models are installed: `ollama list`

4. **"Permission denied" on activation script**
   - Make executable: `chmod +x activate_mac.sh`

5. **Audio issues**
   - Verify BlackHole is set as output device
   - Check Audio MIDI Setup configuration
   - Restart the application

6. **Microphone selection issues**
   - Run microphone selection manually: `python config/microphone_selector.py`
   - Check if your microphone is detected: `python test_microphone_selection.py`
   - Delete saved configuration to reset: `rm microphone_config.json`

7. **Screen recording permission issues**
   - Go to System Settings > Privacy & Security > Screen & System Audio Recording
   - Ensure Terminal is enabled in the list
   - Restart Terminal after granting permission
   - If permission is denied, restart your Mac and try again

### Performance Optimization

1. **Close unnecessary applications** to free up RAM
2. **Use Activity Monitor** to check memory usage
3. **Consider upgrading RAM** if you experience slowdowns

## Environment Variables

The following environment variables are set automatically by the activation script:
- `OLLAMA_FLASH_ATTENTION=1` - Enables flash attention
- `OLLAMA_KV_CACHE_TYPE=q8_0` - Optimizes memory usage
- `OLLAMA_MAX_LOADED_MODELS=2` - Limits concurrent models
- `OLLAMA_MAX_QUEUE_MODELS=3` - Sets queue limit

## File Structure

```
vector_companion-main/
├── activate_mac.sh          # Mac activation script
├── config/
│   ├── config.py           # Original config
│   └── config_mac.py       # Mac-optimized config
├── vector_companion_env/    # Python virtual environment
├── requirements_mac.txt    # Mac-compatible dependencies
└── MAC_SETUP_GUIDE.md      # This guide
```

## Next Steps

1. **Test the setup** by running the activation script
2. **Configure your preferred agents** in `config/config_mac.py`
3. **Set up API keys** if you plan to use external services
4. **Customize voice samples** in the `agent_voice_samples/` directory

## Support

If you encounter issues:
1. Check this guide first
2. Verify all prerequisites are met
3. Check the main README.md for additional information
4. Ensure all dependencies are properly installed

## Notes

- The setup uses smaller models for better Mac compatibility
- CUDA is disabled in favor of MPS (Metal Performance Shaders)
- File paths have been updated for macOS compatibility
- Audio loopback is essential for the application to work properly
