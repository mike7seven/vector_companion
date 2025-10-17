import pyaudio

def find_microphone_by_name(name_pattern):
    p = pyaudio.PyAudio()
    
    for i in range(p.get_device_count()):
        device_info = p.get_device_info_by_index(i)
        if device_info['maxInputChannels'] > 0 and name_pattern.lower() in device_info['name'].lower():
            print(f"Found microphone: {device_info['name']}")
            return i
    
    p.terminate()
    return None

# Example usage:
find_microphone_by_name("MacBook Pro Microphone")