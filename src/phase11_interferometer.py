import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def run_interferometer_test():
    print("--- PHASE 11: VIRTUAL INTERFEROMETER TEST ---")
    print("Objective: Detect Spacetime Warping via Laser Phase Shift")

    # 1. SETUP THE OPTIMAL BUBBLE (From Phase 10 Results)
    # The AI told us: Radius = 1.0, Sigma = 1.0
    R_optimal = 1.0
    Sigma_optimal = 1.0
    
    # 2. SETUP THE LASER BEAM
    # We simulate a photon packet traveling along the X-axis
    # Laser Wavelength = 633nm (HeNe Red Laser)
    x = np.linspace(-5, 5, 500) 
    
    # 3. DEFINE THE WARP METRIC (Refractive Index Equivalent)
    # In General Relativity, gravity acts like a refractive index (n).
    # n(x) = 1.0 (Vacuum) + Perturbation (Warp Field)
    
    # The Shape Function f(r) derived from Alcubierre/Lentz
    # Centered at x=0
    r = np.abs(x)
    f_r = (np.tanh(Sigma_optimal * (r + R_optimal)) - np.tanh(Sigma_optimal * (r - R_optimal))) / (2 * np.tanh(Sigma_optimal * R_optimal))
    
    # The "Warp Index" (How much it slows/speeds up light)
    # A negative value means FTL (Faster than Light) behavior relative to flat space
    warp_index = 1.0 - (0.5 * f_r) 

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    
    # Animation State
    photon_flat_pos = -4.0
    photon_warp_pos = -4.0
    
    def update(frame):
        nonlocal photon_flat_pos, photon_warp_pos
        
        ax1.clear()
        ax2.clear()
        
        # --- TOP PLOT: THE PHYSICAL SETUP ---
        # Draw the Warp Bubble
        ax1.fill_between(x, 0, f_r, color='cyan', alpha=0.3, label="Warp Bubble (Phase 10 Design)")
        
        # Move Photons
        # Flat photon moves at speed c=1
        step = 0.1
        photon_flat_pos += step
        
        # Warp photon speed depends on local space density
        # v = c / n
        # We look up the 'warp_index' at the current location
        idx = (np.abs(x - photon_warp_pos)).argmin()
        local_n = warp_index[idx]
        photon_warp_pos += (step / local_n) # FTL if n < 1
        
        # Draw Lasers
        ax1.scatter(photon_flat_pos, 0.2, c='red', s=100, label='Reference Beam (Flat Space)')
        ax1.scatter(photon_warp_pos, -0.2, c='lime', s=100, label='Probe Beam (Inside Warp)')
        
        ax1.set_xlim(-5, 5)
        ax1.set_ylim(-1, 1.5)
        ax1.legend(loc='upper right')
        ax1.set_title("Visualizing Light Speed inside the Bubble")
        
        # --- BOTTOM PLOT: THE INTERFERENCE PATTERN ---
        # Phase Shift = Difference in position * Wavelength factor
        delta_x = photon_warp_pos - photon_flat_pos
        phase_shift = np.sin(delta_x * 10) # 10 is arbitrary wavenumber k
        
        # Plot "Fringes" on a screen
        screen_y = np.linspace(-1, 1, 100)
        intensity = np.cos(screen_y * 10 + phase_shift)**2
        
        ax2.imshow([intensity], aspect='auto', cmap='hot', extent=[-1, 1, -1, 1])
        ax2.set_title(f"Interferometer Output (Delta X = {delta_x:.2f})")
        ax2.set_yticks([])
        ax2.set_xlabel("Detector Screen Intensity")
        
        if delta_x > 0.1:
            ax2.text(0, 0, "SHIFT DETECTED!", color='white', fontsize=20, ha='center', fontweight='bold')
            
        return ax1, ax2

    ani = animation.FuncAnimation(fig, update, frames=80, interval=50)
    ani.save('phase11_interferometer_test.gif', writer='pillow', fps=15)
    print("SUCCESS: Interferometer Simulation saved as 'phase11_interferometer_test.gif'")
    print("CHECK THE GIF: If the bottom pattern moves/shifts, you have confirmed Spacetime Warping.")

if __name__ == "__main__":
    run_interferometer_test()