#!/usr/bin/env python3
"""
Microphone Selection Utility for Vector Companion
This module provides functionality to list available microphones and allow user selection.
"""

import pyaudio
import sys
import os
import json
from typing import List, Dict, Optional

class MicrophoneSelector:
    def __init__(self):
        self.p = pyaudio.PyAudio()
        self.config_file = os.path.join(os.path.dirname(__file__), '..', 'microphone_config.json')
    
    def get_available_microphones(self) -> List[Dict]:
        """
        Get a list of all available microphone input devices.
        
        Returns:
            List of dictionaries containing microphone information
        """
        microphones = []
        
        for i in range(self.p.get_device_count()):
            device_info = self.p.get_device_info_by_index(i)
            # Only include devices that have input channels
            if device_info['maxInputChannels'] > 0:
                microphones.append({
                    'index': i,
                    'name': device_info['name'],
                    'channels': device_info['maxInputChannels'],
                    'sample_rate': device_info['defaultSampleRate']
                })
        
        return microphones
    
    def display_microphones(self, microphones: List[Dict]) -> None:
        """
        Display available microphones in a formatted list.
        
        Args:
            microphones: List of microphone dictionaries
        """
        print("\n🎤 Available Microphones:")
        print("=" * 50)
        
        for i, mic in enumerate(microphones, 1):
            print(f"{i:2d}. {mic['name']}")
            print(f"    Index: {mic['index']}, Channels: {mic['channels']}, Sample Rate: {int(mic['sample_rate'])} Hz")
            print()
    
    def select_microphone_interactive(self) -> Optional[Dict]:
        """
        Interactive microphone selection.
        
        Returns:
            Selected microphone dictionary or None if cancelled
        """
        microphones = self.get_available_microphones()
        
        if not microphones:
            print("❌ No microphones found!")
            return None
        
        self.display_microphones(microphones)
        
        while True:
            try:
                choice = input(f"Select microphone (1-{len(microphones)}, or 'q' to quit): ").strip()
                
                if choice.lower() == 'q':
                    print("❌ Microphone selection cancelled.")
                    return None
                
                choice_num = int(choice)
                if 1 <= choice_num <= len(microphones):
                    selected = microphones[choice_num - 1]
                    print(f"✅ Selected: {selected['name']}")
                    return selected
                else:
                    print(f"❌ Please enter a number between 1 and {len(microphones)}")
                    
            except ValueError:
                print("❌ Please enter a valid number or 'q' to quit")
            except KeyboardInterrupt:
                print("\n❌ Microphone selection cancelled.")
                return None
    
    def save_microphone_config(self, microphone: Dict) -> None:
        """
        Save the selected microphone configuration to a JSON file.
        
        Args:
            microphone: Selected microphone dictionary
        """
        config = {
            'selected_microphone': {
                'index': microphone['index'],
                'name': microphone['name'],
                'channels': microphone['channels'],
                'sample_rate': microphone['sample_rate']
            },
            'last_updated': __import__('datetime').datetime.now().isoformat()
        }
        
        try:
            with open(self.config_file, 'w') as f:
                json.dump(config, f, indent=2)
            print(f"💾 Microphone configuration saved to {self.config_file}")
        except Exception as e:
            print(f"❌ Error saving configuration: {e}")
    
    def load_microphone_config(self) -> Optional[Dict]:
        """
        Load microphone configuration from JSON file.
        
        Returns:
            Microphone configuration dictionary or None if not found
        """
        if not os.path.exists(self.config_file):
            return None
        
        try:
            with open(self.config_file, 'r') as f:
                config = json.load(f)
            return config.get('selected_microphone')
        except Exception as e:
            print(f"❌ Error loading configuration: {e}")
            return None
    
    def get_microphone_by_name(self, name_pattern: str) -> Optional[Dict]:
        """
        Find a microphone by name pattern.
        
        Args:
            name_pattern: Pattern to match in microphone name
            
        Returns:
            Microphone dictionary or None if not found
        """
        microphones = self.get_available_microphones()
        
        for mic in microphones:
            if name_pattern.lower() in mic['name'].lower():
                return mic
        
        return None
    
    def cleanup(self):
        """Clean up PyAudio instance."""
        self.p.terminate()

def main():
    """Main function for command-line usage."""
    selector = MicrophoneSelector()
    
    try:
        # Check if there's a saved configuration
        saved_config = selector.load_microphone_config()
        if saved_config:
            print(f"📋 Found saved microphone: {saved_config['name']}")
            use_saved = input("Use saved microphone? (y/n): ").strip().lower()
            if use_saved == 'y':
                print(f"✅ Using saved microphone: {saved_config['name']}")
                return saved_config
        
        # Interactive selection
        selected = selector.select_microphone_interactive()
        if selected:
            save_choice = input("Save this microphone as default? (y/n): ").strip().lower()
            if save_choice == 'y':
                selector.save_microphone_config(selected)
            return selected
        
        return None
        
    finally:
        selector.cleanup()

if __name__ == "__main__":
    main()
