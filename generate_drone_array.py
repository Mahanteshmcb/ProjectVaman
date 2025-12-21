import matplotlib.pyplot as plt
import numpy as np

def generate_honeycomb_template():
    print("Generating Stage 2 Drone Array (Honeycomb Pattern)...")
    
    # Configuration
    num_transducers = 74
    transducer_dia_mm = 10.0  # Standard T40 sensor
    gap_mm = 1.0              # Space between sensors
    pitch = transducer_dia_mm + gap_mm
    
    # Hexagonal Grid Logic (Spiral generation)
    # We generate points in rings around a center [0,0]
    points = [[0, 0]]
    
    layer = 1
    while len(points) < num_transducers:
        # Move to the start of the next layer (go 'up' one radius)
        # Hex axial directions
        directions = [
            (np.cos(np.radians(30)), np.sin(np.radians(30))),   # Top Right
            (0, 1),                                             # Top
            (np.cos(np.radians(150)), np.sin(np.radians(150))), # Top Left
            (np.cos(np.radians(210)), np.sin(np.radians(210))), # Bottom Left
            (0, -1),                                            # Bottom
            (np.cos(np.radians(330)), np.sin(np.radians(330)))  # Bottom Right
        ]
        
        # In a hex grid, you take 'layer' steps in 6 directions
        # We start at (layer * pitch, 0) in polar logic somewhat, 
        # but easier to just walk the hex rings.
        
        # Simplified Hex Walker:
        # Start at 3 o'clock position for the layer
        x = layer * pitch
        y = 0
        
        # Current ring walk
        # For a ring 'n', we have 6 sides, each side has 'n' steps.
        # But wait, standard spiral coordinate generation is easier.
        
        # Let's use a q,r axial system for robustness
        for q in range(-layer, layer + 1):
            for r in range(max(-layer, -q-layer), min(layer, -q+layer) + 1):
                # Convert axial to cartesian
                cx = pitch * (3/2 * q)
                cy = pitch * (np.sqrt(3)/2 * q  +  np.sqrt(3) * r)
                
                # Check if point acts as new layer (distance check)
                # Actually, simpler method: just generate a massive grid and trim center
                pass

    # RESTARTING LOGIC with simpler "Fill" method to guarantee 74 points
    # We create a large grid and keep the 74 closest to center.
    
    candidate_points = []
    grid_size = 6 # Sufficient radius
    for q in range(-grid_size, grid_size + 1):
        for r in range(-grid_size, grid_size + 1):
            s = -q - r
            if abs(s) <= grid_size:
                # Convert to Cartesian (mm)
                x = (q * pitch) + (r * pitch * 0.5)
                # Correct Y scaling for hex
                y = (r * pitch * np.sqrt(3) / 2)
                
                dist = np.sqrt(x**2 + y**2)
                candidate_points.append((dist, x, y))
    
    # Sort by distance from center to make a circle/cluster
    candidate_points.sort(key=lambda p: p[0])
    
    # Select top 74
    final_points = candidate_points[:num_transducers]
    
    # --- PLOTTING ---
    plt.figure(figsize=(8.27, 11.69)) # A4 Paper
    ax = plt.gca()
    
    x_vals = [p[1]/10 for p in final_points] # Convert mm to cm for plot labels
    y_vals = [p[2]/10 for p in final_points]
    
    # Plot Circles
    for i, (d, x, y) in enumerate(final_points):
        # Draw the drill hole (10mm dia)
        circle = plt.Circle((x/10, y/10), radius=(transducer_dia_mm/2)/10, 
                            fill=False, edgecolor='black', linewidth=1.5)
        ax.add_patch(circle)
        
        # Label ID
        plt.text(x/10, y/10, str(i), fontsize=6, ha='center', va='center')

    # Add Center Crosshair
    plt.scatter(0, 0, marker='+', c='red', s=50)
    
    plt.title(f"Stage 2 Drone: Honeycomb Array ({num_transducers} Emitters)\nSCALE 1:1 (Check 10mm Circle)")
    plt.axis('equal')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.xlabel("cm")
    plt.ylabel("cm")
    
    # Force axis to match A4 somewhat to ensure print scale
    plt.xlim(-10, 10)
    plt.ylim(-14, 14)
    
    filename = "drone_array_template.pdf"
    plt.savefig(filename)
    print(f"SUCCESS: Saved '{filename}'. This has exactly {len(final_points)} holes.")

if __name__ == "__main__":
    generate_honeycomb_template()