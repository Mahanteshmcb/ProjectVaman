import pandas as pd
import numpy as np
import os

def export_simulation_data():
    print("--- STEP 1: EXPORTING DATA FOR BLENDER ---")
    
    # 1. Check for the Blueprint
    if not os.path.exists("warp_drive_blueprint.csv"):
        print("Error: warp_drive_blueprint.csv not found!")
        return

    # 2. Export Emitter Positions (The Hardware)
    df = pd.read_csv("warp_drive_blueprint.csv")
    # We only need x, y, z
    df[['x', 'y', 'z']].to_csv("visual_assets/blender_emitters.csv", index=False)
    print(f"✅ Hardware Map: Exported {len(df)} emitter positions.")

    # 3. Export Flight Path (The Animation)
    # We create 500 frames of animation data
    frames = 500
    telemetry = []
    
    for f in range(frames):
        # Time progress (0.0 to 1.0)
        t = f / frames
        
        # A. POSITION LOGIC (Earth -> Mars)
        if t < 0.2: 
            # Orbit Phase (Slow drift)
            z_pos = t * 10 
            warp_state = 0.0
            power = 0.0
        elif t < 0.8:
            # WARP PHASE (Fast Travel)
            # Exponential distance jump
            z_pos = 100 + (t - 0.2) * 5000 
            warp_state = 1.0
            power = 50.0 # High Glow
        else:
            # Arrival Phase
            z_pos = 3100 + (t - 0.8) * 50 # Slowing down
            warp_state = 0.0
            power = 5.0
            
        telemetry.append([z_pos, warp_state, power])
        
    df_anim = pd.DataFrame(telemetry, columns=['z', 'warp', 'power'])
    df_anim.to_csv("visual_assets/blender_flight_path.csv", index=False)
    print(f"✅ Flight Path: Exported {frames} frames of telemetry.")
    print("-> NOW: Open Blender and run the 'Visualization Script'.")

if __name__ == "__main__":
    if not os.path.exists("visual_assets"):
        os.mkdir("visual_assets")
    export_simulation_data()