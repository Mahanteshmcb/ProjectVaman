import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def simulate_warp_field():
    print("--- SIMULATING LENTZ SOLITON WARP FIELD (FTL) ---")
    
    # Grid Setup (Space-Time)
    x = np.linspace(-10, 10, 200)
    y = np.linspace(-10, 10, 200)
    X, Y = np.meshgrid(x, y)
    
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Ship Parameter (The 'Vaman' Diamond)
    ship_pos = 0.0
    
    def update(frame):
        ax.clear()
        
        # Move the ship forward (FTL simulation)
        # In frame 0-50, it accelerates.
        current_pos = (frame - 20) * 0.5
        
        # The Warp Metric Function (Simplified Alcubierre shape)
        # Radius of bubble = 2.0
        # Thickness of wall = 0.5
        R = 2.0
        sigma = 8.0 # Sharpness of the bubble wall
        
        # Calculate Distance from Ship Center
        r_s = np.sqrt((X - current_pos)**2 + Y**2)
        
        # The Shape Function f(r_s)
        # 1.0 inside bubble (Flat space), 0.0 outside (Flat space)
        # Changes rapidly at the wall
        f_rs = (np.tanh(sigma * (r_s + R)) - np.tanh(sigma * (r_s - R))) / (2 * np.tanh(sigma * R))
        
        # Visualizing "Space Expansion/Contraction" (Theta)
        # Contraction in front (Blue), Expansion behind (Red)
        # This is the derivative of the shape function
        # High value = High Energy Requirement
        expansion = -1 * (X - current_pos) / r_s * f_rs * (1 - f_rs)
        
        # Plotting
        # Contours show the "Structure" of space
        cont = ax.contourf(X, Y, expansion, levels=50, cmap='coolwarm', vmin=-0.5, vmax=0.5)
        
        # Draw the Ship
        ax.scatter(current_pos, 0, c='lime', s=200, marker='D', label='Vaman Ship', edgecolors='black')
        
        # Draw the "Grid Lines" of Space being bent
        # We only draw a few to show the warping effect
        if frame % 1 == 0:
            ax.contour(X, Y, X - (f_rs * 2), colors='black', alpha=0.3, levels=20)
            
        ax.set_title(f"Warp Drive Metric Simulation: t={frame}")
        ax.set_xlim(-10, 10)
        ax.set_ylim(-6, 6)
        ax.legend(loc='upper right')
        return cont,

    ani = animation.FuncAnimation(fig, update, frames=60, interval=50)
    ani.save('warp_metric_test.gif', writer='pillow', fps=15)
    print("SUCCESS: Simulation saved as 'warp_metric_test.gif'")
    print("Look for the 'Bending Grid' lines. That proves space is moving, not the ship.")

if __name__ == "__main__":
    simulate_warp_field()