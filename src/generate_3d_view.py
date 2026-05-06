import matplotlib.pyplot as plt
import numpy as np

def plot_3d_vaman_ship():
    print("Generating 3D Vaman Ship Geometry...")
    
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')
    
    # --- CONFIGURATION ---
    # The Ship is a "Bicone" (Diamond Shape)
    radius = 5.0   # Radius of the central ring (equator)
    height = 3.0   # Height of the top/bottom cones
    num_points = 74
    
    # --- GENERATE COORDINATES ---
    xs, ys, zs = [], [], []
    
    # 1. The Equator Ring (Central Warp Ring) - 24 Transducers
    # These create the "Hard Wall" of the warp bubble.
    for i in range(24):
        theta = (2 * np.pi / 24) * i
        xs.append(radius * np.cos(theta))
        ys.append(radius * np.sin(theta))
        zs.append(0) # Z = 0 (Middle)

    # 2. The Upper Hull (Top Cone) - 25 Transducers
    # Spiral pattern up to the tip
    for i in range(25):
        # Golden Angle spiral for uniform distribution
        indices = i + 0.5
        phi = np.arccos(1 - 2 * indices / 25)
        golden_angle = np.pi * (3 - np.sqrt(5))
        theta = golden_angle * indices
        
        # Scale to cone shape
        r = radius * (1 - (i/25)) # Radius shrinks as we go up
        z = height * (i/25)       # Z goes up
        
        xs.append(r * np.cos(theta))
        ys.append(r * np.sin(theta))
        zs.append(z)

    # 3. The Lower Hull (Bottom Cone) - 25 Transducers
    # Spiral pattern down to the bottom tip
    for i in range(25):
        indices = i + 0.5
        phi = np.arccos(1 - 2 * indices / 25)
        golden_angle = np.pi * (3 - np.sqrt(5))
        theta = golden_angle * indices
        
        # Scale to cone shape
        r = radius * (1 - (i/25))
        z = -height * (i/25)      # Z goes DOWN (Negative)
        
        xs.append(r * np.cos(theta))
        ys.append(r * np.sin(theta))
        zs.append(z)

    # --- PLOTTING ---
    # Plot the Transducers (Green Dots)
    ax.scatter(xs, ys, zs, c='lime', s=50, edgecolors='black', label='Field Emitters')
    
    # Draw the Wireframe (The Hull Structure)
    # Connect top tip to equator to bottom tip
    for i in range(0, 360, 30): # Draw structural lines every 30 degrees
        rad = np.radians(i)
        x_rim = radius * np.cos(rad)
        y_rim = radius * np.sin(rad)
        
        # Top Rib
        ax.plot([0, x_rim], [0, y_rim], [height, 0], color='gray', alpha=0.3)
        # Bottom Rib
        ax.plot([0, x_rim], [0, y_rim], [-height, 0], color='gray', alpha=0.3)
        
    # Draw Equator Rim
    theta_circ = np.linspace(0, 2*np.pi, 100)
    ax.plot(radius * np.cos(theta_circ), radius * np.sin(theta_circ), 0, color='blue', alpha=0.5)

    # Formatting
    ax.set_title(f"3D Vaman Ship Geometry\n{len(xs)} Emitters in Biconic Array")
    ax.set_xlabel("X (Width)")
    ax.set_ylabel("Y (Length)")
    ax.set_zlabel("Z (Height)")
    ax.set_xlim(-6, 6)
    ax.set_ylim(-6, 6)
    ax.set_zlim(-4, 4)
    ax.legend()
    
    # Save View
    filename = "vaman_3d_geometry.png"
    plt.savefig(filename)
    print(f"SUCCESS: Saved 3D Plot to {filename}")
    plt.show()

if __name__ == "__main__":
    plot_3d_vaman_ship()