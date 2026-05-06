import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def generate_hardware_code():
    print("--- PROJECT VAMAN: HARDWARE COMPILER ---")
    
    # 1. Load the Blueprint
    try:
        df = pd.read_csv("warp_drive_blueprint.csv")
    except:
        print("Error: warp_drive_blueprint.csv not found.")
        return

    # 2. Slice the "Equatorial Ring" (Z near 0)
    # We take a thin slice of the engine to build as a ring array
    ring_slice = df[(df['z'] > -0.2) & (df['z'] < 0.2)].copy()
    
    print(f"Full Blueprint: {len(df)} points")
    print(f"Ring Slice Selected: {len(ring_slice)} points")
    
    # 3. Hardware Parameters (Standard Ultrasonic Transducers)
    FREQ = 40000 # 40kHz
    SPEED_OF_SOUND = 34300 # cm/s
    WAVELENGTH = SPEED_OF_SOUND / FREQ # ~0.8575 cm
    
    # 4. Normalize Coordinates to Test Rig Size (e.g., 10cm radius)
    # Map the theoretical coordinates to real centimeters
    scale_factor = 5.0 # Scale up so the ring fits on a desk
    ring_slice['real_x'] = ring_slice['x'] * scale_factor
    ring_slice['real_y'] = ring_slice['y'] * scale_factor
    
    # 5. Calculate Phase Delays
    # We want all waves to arrive at the Center (0,0) at the same time to create the "Trap"
    # Distance d = sqrt(x^2 + y^2)
    # Phase Shift = (Distance % Wavelength) / Wavelength
    
    distances = np.sqrt(ring_slice['real_x']**2 + ring_slice['real_y']**2)
    
    # Calculate Phase in Microseconds (for Arduino)
    # Time to travel = Distance / Speed
    # We want the 'remainder' time to sync phases
    period_us = 1000000 / FREQ # 25 microseconds
    travel_time_us = (distances / SPEED_OF_SOUND) * 1000000
    phase_delay_us = travel_time_us % period_us
    
    # Invert phase (focusing)
    phase_delay_us = period_us - phase_delay_us
    
    ring_slice['phase_us'] = phase_delay_us.astype(int)
    
    # 6. Visualize the Rig to Build
    plt.figure(figsize=(6, 6))
    plt.scatter(ring_slice['real_x'], ring_slice['real_y'], c=ring_slice['phase_us'], cmap='twilight_shifted', s=50)
    plt.colorbar(label='Phase Delay (µs)')
    plt.scatter(0, 0, marker='+', c='red', s=100, label='Levitation Point')
    plt.title(f"Prototype Vaman: Emitter Ring ({len(ring_slice)} Transducers)")
    plt.xlabel("cm")
    plt.ylabel("cm")
    plt.grid(True)
    plt.legend()
    plt.savefig("hardware_schematic.png")
    
    # 7. GENERATE ARDUINO C++ CODE
    print("\nGenerating 'vaman_firmware.ino'...")
    
    with open("vaman_firmware.ino", "w") as f:
        f.write("// PROJECT VAMAN: PROTOTYPE 1 FIRMWARE\n")
        f.write(f"// Generated from Metric Blueprint. Emitters: {len(ring_slice)}\n\n")
        
        f.write("const int num_emitters = " + str(len(ring_slice)) + ";\n")
        f.write("// Phase Delays (microseconds) for each emitter to create the Soliton\n")
        f.write("const int phase_delays[] = {\n")
        
        delays = ring_slice['phase_us'].values
        for i, d in enumerate(delays):
            f.write(f"  {d}")
            if i < len(delays) - 1: f.write(",")
            f.write("\n")
            
        f.write("};\n")
        f.write("\n// TODO: Map these array indices to physical Digital Pins\n")
        
    print(f"SUCCESS: 'hardware_schematic.png' and 'vaman_firmware.ino' generated.")
    print(f"You need approx {len(ring_slice)} ultrasonic transducers for this test.")

if __name__ == "__main__":
    generate_hardware_code()