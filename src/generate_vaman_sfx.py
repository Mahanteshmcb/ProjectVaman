import wave
import math
import struct
import random
import os

# CONFIGURATION
PROJECT_PATH = "C:/Users/Mahantesh/DevelopmentProjects/ProjectVaman/"
AUDIO_PATH = os.path.join(PROJECT_PATH, "visual_assets/audio")

if not os.path.exists(AUDIO_PATH):
    os.makedirs(AUDIO_PATH)

SAMPLE_RATE = 44100

def save_wav(filename, data):
    # Standard WAV file writer
    filepath = os.path.join(AUDIO_PATH, filename)
    with wave.open(filepath, 'w') as f:
        f.setnchannels(1) # Mono
        f.setsampwidth(2) # 16-bit
        f.setframerate(SAMPLE_RATE)
        for sample in data:
            # Clamp to 16-bit range
            sample = max(-32767, min(32767, int(sample * 32767)))
            f.writeframes(struct.pack('<h', sample))
    print(f"✅ Generated: {filename}")

def generate_sounds():
    print("--- SYNTHESIZING WARP DRIVE AUDIO ASSETS ---")

    # 1. IDLE HUM (60Hz Barium Titanate Resonance)
    # Deep, steady vibration
    print("-> Synthesizing: Idle Hum...")
    duration = 5.0 # seconds
    data = []
    for i in range(int(SAMPLE_RATE * duration)):
        t = i / SAMPLE_RATE
        # Mix 60Hz with 120Hz harmonic
        val = 0.5 * math.sin(2 * math.pi * 60 * t) + 0.25 * math.sin(2 * math.pi * 120 * t)
        data.append(val * 0.5)
    save_wav("01_idle_hum.wav", data)

    # 2. CAPACITOR CHARGE (The Rising Whine)
    # Frequency sweep from 100Hz to 2000Hz (Shepard Tone effect)
    print("-> Synthesizing: Capacitor Charge...")
    duration = 8.0
    data = []
    f_start = 100
    f_end = 2000
    for i in range(int(SAMPLE_RATE * duration)):
        t = i / SAMPLE_RATE
        # Linear Chirp Formula
        k = (f_end - f_start) / duration
        freq = f_start + k * t
        # Add a "pulsing" amplitude (LFO) to make it sound dangerous
        lfo = 0.5 + 0.5 * math.sin(2 * math.pi * 8 * t) 
        val = math.sin(2 * math.pi * (f_start * t + (k/2)*t*t))
        data.append(val * lfo * 0.8)
    save_wav("02_charge_up.wav", data)

    # 3. WARP BANG (The Event)
    # Sudden White Noise burst + Exponential Decay (Thunderclap)
    print("-> Synthesizing: Warp Event...")
    duration = 4.0
    data = []
    for i in range(int(SAMPLE_RATE * duration)):
        t = i / SAMPLE_RATE
        # White Noise
        noise = random.uniform(-1, 1)
        # Exponential Decay Envelope
        envelope = math.exp(-5 * t)
        data.append(noise * envelope)
    save_wav("03_warp_bang.wav", data)

    # 4. TELEMETRY CHIRPS (HUD Data)
    # High tech computer beeps
    print("-> Synthesizing: HUD Beeps...")
    duration = 0.1
    data = []
    for i in range(int(SAMPLE_RATE * duration)):
        t = i / SAMPLE_RATE
        val = math.sin(2 * math.pi * 3000 * t)
        data.append(val * 0.3)
    save_wav("04_data_chirp.wav", data)

if __name__ == "__main__":
    generate_sounds()