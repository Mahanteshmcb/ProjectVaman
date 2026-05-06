import pandas as pd
import numpy as np
import sys

def generate_stl():
    print("Generating 3D Printable Frame (Vaman_Ring.stl)...")
    
    # 1. Load the Slice
    try:
        df = pd.read_csv("warp_drive_blueprint.csv")
    except:
        print("Error: CSV not found.")
        return

    # Filter for the same slice as the hardware map
    ring = df[(df['z'] > -0.2) & (df['z'] < 0.2)].copy()
    
    # Scale to cm (Same as hardware map)
    scale = 5.0 
    x_coords = ring['x'].values.astype(np.float64) * scale
    y_coords = ring['y'].values.astype(np.float64) * scale
    
    # 2. Write an OpenSCAD script (Easiest way to make 3D holes)
    # OpenSCAD is a free CAD tool for coders.
    
    with open("vaman_frame.scad", "w") as f:
        f.write("// Project Vaman Emitter Ring\n")
        f.write("$fn=50; // Resolution\n")
        f.write("difference() {\n")
        
        # A. The Main Plate (A rectangle or large disk to hold everything)
        f.write("    cube([160, 160, 10], center=true); \n")
        
        # B. The Holes (Subtracting cylinders at emitter positions)
        f.write("    union() {\n")
        
        for x, y in zip(x_coords, y_coords):
            # 10mm hole for the transducer (standard size is 9.8mm)
            # We scale coordinates by 10 to convert cm to mm
            f.write(f"        translate([{x*10}, {y*10}, 0]) cylinder(h=20, d=10.2, center=true);\n")
            
        f.write("    }\n")
        f.write("}\n")
        
    print(f"SUCCESS: Generated 'vaman_frame.scad' with {len(ring)} holes.")
    print("Instructions:")
    print("1. Download 'OpenSCAD' (Free).")
    print("2. Open 'vaman_frame.scad'.")
    print("3. Click 'Render' -> 'Export as STL'.")
    print("4. 3D Print this plate.")

if __name__ == "__main__":
    generate_stl()