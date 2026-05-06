import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def simulate_vortex_trap():
    print("--- VIRTUAL PROTOTYPE V2: VORTEX TRAP SIMULATION ---")
    
    # 1. Load Hardware Map
    try:
        df = pd.read_csv("warp_drive_blueprint.csv")
    except:
        print("Error: Blueprint not found.")
        return

    ring = df[(df['z'] > -0.2) & (df['z'] < 0.2)].copy()
    scale = 5.0 
    emitters_x = ring['x'].values * scale
    emitters_y = ring['y'].values * scale
    
    # 2. Physics Constants
    freq = 40000 
    wavelength = 34300 / freq 
    k = 2 * np.pi / wavelength 
    
    # 3. Grid Setup
    grid_res = 200
    limit = 2.5
    x = np.linspace(-limit, limit, grid_res)
    y = np.linspace(-limit, limit, grid_res)
    X, Y = np.meshgrid(x, y)
    
    total_pressure = np.zeros_like(X, dtype=np.complex128)
    
    print(f"Applying Topological Charge m=1 (Vortex Mode) to {len(ring)} emitters...")
    
    # 4. CALCULATE INTERFERENCE WITH VORTEX LOGIC
    for ex, ey in zip(emitters_x, emitters_y):
        # Distance from emitter to grid point
        d_grid = np.sqrt((X - ex)**2 + (Y - ey)**2)
        
        # --- THE FIX IS HERE ---
        # Old Logic: Phase = -k * distance (Focuses energy AT center)
        # New Logic: Phase = -k * distance + Angle (Spins energy AROUND center)
        
        dist_to_center = np.sqrt(ex**2 + ey**2)
        angle_to_center = np.arctan2(ey, ex) # Returns angle in radians (-pi to pi)
        
        # Topological Charge m=1 (One full twist around the circle)
        m = 1 
        vortex_phase = m * angle_to_center
        
        # We combine Focusing + Spinning
        required_phase = -k * dist_to_center + vortex_phase
        
        # Wave Equation
        wave = (1 / (d_grid + 0.1)) * np.exp(1j * (k * d_grid + required_phase))
        total_pressure += wave
        
    # 5. Visualize
    amplitude = np.abs(total_pressure)
    
    plt.figure(figsize=(10, 8))
    plt.contourf(X, Y, amplitude, levels=100, cmap='inferno')
    plt.colorbar(label='Acoustic Pressure (Force)')
    
    # Mark Center
    plt.scatter(0, 0, c='cyan', marker='+', s=100, label='Pilot (Safe Zone)')
    
    plt.title(f"Vortex Mode: Topological Charge m=1 ({len(ring)} Emitters)")
    plt.xlabel("cm")
    plt.ylabel("cm")
    plt.legend()
    
    plt.savefig("simulation_vortex.png")
    print("Saved 'simulation_vortex.png'.")
    plt.show()

if __name__ == "__main__":
    simulate_vortex_trap()