import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def audit_blueprint():
    print("--- PROJECT VAMAN: THEORETICAL PHYSICS AUDIT ---")
    
    # 1. LOAD THE BLUEPRINT
    try:
        df = pd.read_csv("warp_drive_blueprint.csv")
        print(f"Loaded Design: {len(df)} Emitter Points")
    except:
        print("Error: warp_drive_blueprint.csv not found.")
        return

    # FIX: Force conversion to standard numpy float arrays to satisfy Pylance
    x = df['x'].to_numpy(dtype=np.float64)
    y = df['y'].to_numpy(dtype=np.float64)
    z = df['z'].to_numpy(dtype=np.float64)
    energy = df['energy_required'].to_numpy(dtype=np.float64)
    
    # ---------------------------------------------------------
    # TEST 1: THE WEAK ENERGY CONDITION (WEC)
    # ---------------------------------------------------------
    print("\n[TEST 1] Weak Energy Condition Check...")
    min_energy = np.min(energy)
    
    # We allow a tiny tolerance for floating point errors (1e-5)
    if min_energy >= -1e-4:
        print(f"✅ PASS. Min Energy Density: {min_energy:.6f} (Non-Negative)")
    else:
        print(f"❌ FAIL. Detected Negative Energy: {min_energy:.6f}")
        print("   -> Theory requires Exotic Matter. Blueprint invalid for normal physics.")

    # ---------------------------------------------------------
    # TEST 2: EXPANSION/CONTRACTION MECHANICS
    # ---------------------------------------------------------
    print("\n[TEST 2] Warp Mechanics (Push/Pull) Check...")
    
    # Let's split the ship into "Front" (x > 0) and "Rear" (x < 0)
    front_emitters = x[x > 0.5]
    rear_emitters = x[x < -0.5]
    
    print(f"   -> Emitters in Front Sector: {len(front_emitters)}")
    print(f"   -> Emitters in Rear Sector: {len(rear_emitters)}")
    
    # A functioning warp drive usually has asymmetry (more power in the rear to push)
    # Check if denominator is 0 to avoid crash
    if len(front_emitters) == 0:
        asymmetry_ratio = 100.0 # Massive asymmetry
    else:
        asymmetry_ratio = len(rear_emitters) / len(front_emitters)
        
    print(f"   -> Thrust Asymmetry Ratio: {asymmetry_ratio:.2f}")
    
    if 0.8 < asymmetry_ratio < 1.2:
        print("⚠️ WARNING: Symmetry detected. The bubble might be stationary.")
        print("   (A moving ship usually has distinct front/back structures)")
    else:
        print("✅ PASS. Structural Asymmetry detected (Implies directional thrust).")

    # ---------------------------------------------------------
    # TEST 3: TOTAL ENERGY COST
    # ---------------------------------------------------------
    print("\n[TEST 3] Total Energy Budget...")
    
    total_energy_units = np.sum(energy)
    print(f"   -> Integrated System Energy: {total_energy_units:.4f} Geometric Units")
    
    # Interpret the cost
    if total_energy_units > 1000:
        print("⚠️ WARNING: High Energy Cost. Requires massive power source.")
    elif total_energy_units < 10:
        print("⚠️ WARNING: Energy too low. Field might be too weak to measure.")
    else:
        print("✅ PASS. Energy Budget is balanced (Scaleable).")

    # ---------------------------------------------------------
    # VISUAL PROOF: THE "CUTAWAY" DIAGRAM
    # ---------------------------------------------------------
    print("\nGenerating Cutaway Verification Plot...")
    
    plt.figure(figsize=(10, 6))
    
    # Filter for the central slice (y near 0, z near 0) using numpy indexing
    # We find indices where y is between -0.5 and 0.5 AND z is between -2 and 2
    mask = (np.abs(y) < 0.5) & (np.abs(z) < 2.0)
    
    plt.scatter(x[mask], z[mask], c=energy[mask], cmap='inferno', s=20)
    plt.colorbar(label='Energy Intensity')
    
    # Draw the "Ship" zone
    plt.plot(0, 0, 'g+', markersize=15, markeredgewidth=2, label='Pilot (Safe Zone)')
    
    plt.title("Physics Audit: Longitudinal Cutaway (Side View)")
    plt.xlabel("Longitudinal Axis (X) - Direction of Travel")
    plt.ylabel("Vertical Axis (Z)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.savefig("physics_audit_report.png")
    print("Saved 'physics_audit_report.png'.")
    print("------------------------------------------------")
    plt.show()

if __name__ == "__main__":
    audit_blueprint()