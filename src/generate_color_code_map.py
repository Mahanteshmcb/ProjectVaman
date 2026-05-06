import matplotlib.pyplot as plt
import numpy as np

def generate_colored_zone_map():
    print("Generating Color-Coded Zone Map...")
    
    # --- CONFIGURATION ---
    num_transducers = 74
    dia_mm = 10.0
    gap_mm = 1.0
    pitch = dia_mm + gap_mm
    
    # --- GENERATE POINTS (Same Honeycomb Logic) ---
    points = []
    points.append((0, 0)) # Center
    
    layer = 1
    while len(points) < num_transducers:
        x = layer * pitch
        y = 0
        directions = [
            (np.cos(np.pi/3 * 2), np.sin(np.pi/3 * 2)), 
            (np.cos(np.pi), np.sin(np.pi)),             
            (np.cos(np.pi/3 * 4), np.sin(np.pi/3 * 4)), 
            (np.cos(np.pi/3 * 5), np.sin(np.pi/3 * 5)), 
            (1, 0),                                     
            (np.cos(np.pi/3), np.sin(np.pi/3))          
        ]
        for dx, dy in directions:
            for step in range(layer):
                if len(points) >= num_transducers: break
                points.append((x, y))
                x += dx * pitch
                y += dy * pitch
        layer += 1
        
    # --- ASSIGN ZONES ---
    # We map IDs to Zones based on position
    zone_a_ids = [] # Center
    zone_b_ids = [] # Top
    zone_c_ids = [] # Bottom
    zone_d_ids = [] # Sides
    
    fig, ax = plt.subplots(figsize=(10, 10))
    
    for i, (x, y) in enumerate(points):
        # LOGIC: 
        # Zone A: The inner 19 sensors (Center + 2 rings)
        # Zone B: Y > 20mm (Top)
        # Zone C: Y < -20mm (Bottom)
        # Zone D: Everything else (Sides)
        
        if i < 19: 
            zone = "A"
            color = 'salmon' # Red-ish
            zone_a_ids.append(i)
        elif y > 20: 
            zone = "B"
            color = 'skyblue' # Blue
            zone_b_ids.append(i)
        elif y < -20: 
            zone = "C"
            color = 'lightgreen' # Green
            zone_c_ids.append(i)
        else: 
            zone = "D"
            color = 'khaki' # Yellow
            zone_d_ids.append(i)
            
        # Draw Circle with Color
        circle = plt.Circle((x, y), radius=dia_mm/2, facecolor=color, edgecolor='black', linewidth=1)
        ax.add_patch(circle)
        
        # Label ID
        plt.text(x, y, str(i), fontsize=7, ha='center', va='center', fontweight='bold')

    # Formatting
    plt.title("PROJECT VAMAN: WIRING ZONES\nRed=Core (A), Blue=North (B), Green=South (C), Yellow=Sides (D)", fontsize=14)
    plt.axis('equal')
    plt.grid(True, linestyle=':', alpha=0.3)
    plt.xlim(-60, 60)
    plt.ylim(-60, 60)
    plt.xlabel("mm")
    plt.ylabel("mm")
    
    # Legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='salmon', edgecolor='black', label=f'Zone A (Center): {len(zone_a_ids)} sensors'),
        Patch(facecolor='skyblue', edgecolor='black', label=f'Zone B (North): {len(zone_b_ids)} sensors'),
        Patch(facecolor='lightgreen', edgecolor='black', label=f'Zone C (South): {len(zone_c_ids)} sensors'),
        Patch(facecolor='khaki', edgecolor='black', label=f'Zone D (Sides): {len(zone_d_ids)} sensors')
    ]
    ax.legend(handles=legend_elements, loc='upper right')
    
    filename = "vaman_wiring_zones.png"
    plt.savefig(filename)
    print(f"SUCCESS: Saved '{filename}'.")
    print(f"Zone A IDs: {zone_a_ids}")
    print(f"Zone B IDs: {zone_b_ids}")

if __name__ == "__main__":
    generate_colored_zone_map()