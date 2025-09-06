import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write 

DEVICE_NAME = 'scrcpy' 
DURATION = 5  # seconds
OUTPUT_FILENAME = "output.wav" 

try:
    device_info = sd.query_devices(DEVICE_NAME, 'input')
    print(device_info)
    SAMPLE_RATE = int(device_info['default_samplerate'])
    CHANNELS = device_info['max_input_channels']
    print(f"Device '{DEVICE_NAME}' found.")
    print(f"Using automatically detected sample rate: {SAMPLE_RATE} Hz")
    print(f"Recording for {DURATION} seconds...")
    
    # Record audio data into a NumPy array
    recording = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        device=DEVICE_NAME,
        blocking=True 
    )

    write(OUTPUT_FILENAME, SAMPLE_RATE, recording)
    print(f"Audio saved to {OUTPUT_FILENAME}")

except Exception as e:
    print(f"An error occurred: {e}")