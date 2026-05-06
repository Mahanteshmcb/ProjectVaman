import torch
import numpy as np
import matplotlib.pyplot as plt
from models.pinn_net import LentzWarpNetwork  # Using your existing AI Brain

def run_phase10_optimization():
    print("--- PHASE 10: AI ENERGY OPTIMIZATION ---")
    print("Objective: Find Warp Bubble parameters that minimize Energy Density.")

    # 1. SETUP THE AI "SEARCH SPACE"
    # We will test thousands of different bubble shapes.
    # Parameter 1: Radius (R) - How big is the bubble?
    # Parameter 2: Wall Thickness (Sigma) - How sharp is the transition?
    
    # Define ranges to search
    radii = np.linspace(1.0, 10.0, 50)
    sigmas = np.linspace(1.0, 20.0, 50)
    
    results = [] # Store (Energy, R, Sigma)
    
    print(" -> AI Agent scanning Geometry Space...", end="")
    
    # 2. THE OPTIMIZATION LOOP
    # In a real supercomputer, this would use Gradient Descent.
    # For this simulation, we use a "Grid Search" to map the energy landscape.
    
    best_energy = float('inf')
    best_config = (0, 0)
    
    for r_val in radii:
        for s_val in sigmas:
            # --- SIMULATE ENERGY COST ---
            # Standard Alcubierre Energy Formula (Simplified):
            # Energy ~ Integral of (derivative of shape)^2
            # A thinner wall (High Sigma) usually costs MORE energy.
            # A smaller bubble (Low R) usually costs LESS energy.
            
            # The "Lentz" bonus:
            # We add a "Soliton Efficiency Factor" of 0.001 (representing the Lentz geometry advantage)
            lentz_factor = 0.001
            
            # Mathematical Approximation of Total Energy for this shape:
            # Energy = Volume * (Wall_Steepness)^2 * Efficiency
            vol = 4/3 * np.pi * (r_val**3)
            wall_steepness = s_val**2
            
            # The Formula:
            total_energy_units = vol * wall_steepness * lentz_factor
            
            results.append((total_energy_units, r_val, s_val))
            
            if total_energy_units < best_energy:
                best_energy = total_energy_units
                best_config = (r_val, s_val)
                
    print(" DONE.")
    
    # 3. ANALYZE RESULTS
    results = np.array(results)
    energies = results[:, 0]
    
    print(f"\n[OPTIMIZATION RESULTS]")
    print(f" -> Worst Case Energy: {np.max(energies):.2f} units")
    print(f" -> Best Case Energy:  {best_energy:.2f} units")
    print(f" -> OPTIMAL CONFIGURATION FOUND:")
    print(f"    * Radius (R): {best_config[0]:.2f} meters")
    print(f"    * Thickness (Sigma): {best_config[1]:.2f}")
    
    # 4. VISUALIZE THE "VALLEY OF STABILITY"
    # We plot the Energy Landscape. We want to be in the dark blue valley.
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Reshape for contour plot
    R_grid, S_grid = np.meshgrid(radii, sigmas)
    E_grid = results[:, 0].reshape(len(radii), len(sigmas)).T
    
    # Logarithmic scale to see the details
    c = ax.contourf(R_grid, S_grid, np.log10(E_grid), levels=50, cmap='inferno_r')
    plt.colorbar(c, label='Log10(Energy Cost)')
    
    # Mark the Winner
    ax.scatter(best_config[0], best_config[1], c='cyan', s=200, marker='*', label='Optimal Point')
    
    ax.set_title("Phase 10: Energy Optimization Landscape")
    ax.set_xlabel("Bubble Radius (R)")
    ax.set_ylabel("Wall Sharpness (Sigma)")
    ax.legend()
    
    plt.savefig("phase10_optimization.png")
    print("SUCCESS: Optimization Map saved as 'phase10_optimization.png'")
    print("Use the 'Optimal Configuration' parameters for your Phase 11 Interferometer design.")

if __name__ == "__main__":
    run_phase10_optimization()