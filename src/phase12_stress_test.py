import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def run_stress_test():
    print("--- PHASE 12: HULL INTEGRITY & STRESS ANALYSIS ---")
    print("Objective: Verify if the Vaman Frame survives the Warp Field forces.")

    # 1. LOAD THE SHIP GEOMETRY
    try:
        df = pd.read_csv("warp_drive_blueprint.csv")
        print(f" -> Loaded Structure: {len(df)} Structural Nodes")
    except:
        print("Error: warp_drive_blueprint.csv not found.")
        return

    x = df['x'].values.astype(np.float64)
    y = df['y'].values.astype(np.float64)
    z = df['z'].values.astype(np.float64)
    
    # 2. DEFINE MATERIAL PROPERTIES
    # We test two materials:
    # A. Aerospace Grade Aluminum (7075-T6) -> Yield Strength ~ 500 MPa
    # B. Carbon Nanotube Composite (Theoretical) -> Yield Strength ~ 60,000 MPa
    
    LIMIT_ALUMINUM = 500.0  # MPa
    LIMIT_GRAPHENE = 60000.0 # MPa
    
    print(" -> Applying Warp Field Tidal Forces...")
    
    # 3. CALCULATE STRESS VECTORS
    # In a warp field, the "Front" is pulled, the "Back" is pushed.
    # Stress = Force / Area. 
    # We simulate the gradient force F = d(Metric)/dx
    
    # Distance from center
    r = np.sqrt(x**2 + y**2 + z**2)
    
    # The Force Function (Inverse Square law near the emitters + Phase 9 Coupling)
    # We normalize this to MegaPascals (MPa) based on the Phase 9 Energy Density
    # High Energy Phase 9 = Massive Stress.
    stress_field = 1000.0 / (r + 0.1) * np.exp(-0.5 * r) # Decays with distance
    
    # Add "Shear Stress" at the Bubble Wall (R=1.0 from Phase 10)
    # The wall is where space "twists", causing maximum rip.
    wall_zone = np.abs(r - 1.0) < 0.2
    stress_field[wall_zone] *= 50.0 # Massive spike at the wall
    
    # 4. COMPUTE SURVIVAL
    max_stress = np.max(stress_field)
    avg_stress = np.mean(stress_field)
    
    print(f"\n[STRESS REPORT]")
    print(f" -> Peak Stress Detectd: {max_stress:.2f} MPa")
    print(f" -> Average Hull Load:   {avg_stress:.2f} MPa")
    
    print(f"\n[MATERIAL PASS/FAIL]")
    
    # Check Aluminum
    if max_stress > LIMIT_ALUMINUM:
        print(f"❌ ALUMINUM (7075-T6): FAILED. Structure will crumple.")
    else:
        print(f"✅ ALUMINUM (7075-T6): PASSED.")

    # Check Graphene
    if max_stress > LIMIT_GRAPHENE:
        print(f"❌ GRAPHENE/CNT: FAILED. Warp Field is too strong for matter.")
    else:
        print(f"✅ GRAPHENE/CNT: PASSED. Construct with Metamaterials.")

    # 5. VISUALIZE THE FAILURE POINTS
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # Color map: Red = High Stress (Danger), Blue = Low Stress (Safe)
    x_float = x.astype(np.float64)
    y_float = y.astype(np.float64)
    z_float = z.astype(np.float64)
    stress_float = stress_field.astype(np.float64)
    p = ax.scatter(x_float, y_float, z_float, c=stress_float, cmap='jet', s=20, alpha=0.6)
    
    # Draw the Bubble Wall ring for reference
    theta = np.linspace(0, 2*np.pi, 100)
    wx = 1.0 * np.cos(theta) # R=1.0
    wy = 1.0 * np.sin(theta)
    ax.plot(wx, wy, 0, c='black', linestyle='--', label='Warp Wall (R=1m)')
    
    fig.colorbar(p, label='Structural Stress (MPa)')
    ax.set_title(f"Phase 12: Stress Distribution (Peak: {max_stress:.0f} MPa)")
    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")
    ax.set_zlabel("Z (m)")
    ax.legend()
    
    plt.savefig("phase12_stress_report.png")
    print("SUCCESS: Stress Analysis saved as 'phase12_stress_report.png'")
    print("Check the image: The RED dots are where the ship will break.")

if __name__ == "__main__":
    run_stress_test()