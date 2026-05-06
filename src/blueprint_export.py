import torch
import numpy as np
from models.pinn_net import LentzWarpNetwork 
import pandas as pd

def export_blueprint():
    # 1. Load the Polished Brain
    device = torch.device("cpu")
    model = LentzWarpNetwork().to(device)
    try:
        model.load_state_dict(torch.load("polished_model.pth"))
        print("Loaded warp geometry.")
    except:
        print("Error: polished_model.pth not found.")
        return

    print("Scanning Spacetime Volume...")
    
    # 2. Create a 3D Volume Scan (x, y, z)
    # We scan a 6x6x6 meter box around the ship
    scan_resolution = 30 
    x = np.linspace(-3, 3, scan_resolution)
    y = np.linspace(-3, 3, scan_resolution)
    z = np.linspace(-3, 3, scan_resolution)
    
    X, Y, Z = np.meshgrid(x, y, z)
    
    # Flatten for AI input
    coords_np = np.stack([np.zeros_like(X.flatten()), # t=0
                          X.flatten(), 
                          Y.flatten(), 
                          Z.flatten()
                         ], axis=1)
    
    coords = torch.tensor(coords_np, dtype=torch.float32, requires_grad=True)
    
    # 3. Calculate Energy Requirements at each point
    beta_x, beta_y, beta_z = model.get_metric_components(coords)
    
    # Derivatives for Theta (Expansion)
    dbeta_x = torch.autograd.grad(beta_x, coords, torch.ones_like(beta_x), create_graph=True)[0]
    dbeta_y = torch.autograd.grad(beta_y, coords, torch.ones_like(beta_y), create_graph=True)[0]
    dbeta_z = torch.autograd.grad(beta_z, coords, torch.ones_like(beta_z), create_graph=True)[0]
    
    theta = dbeta_x[:, 1:2] + dbeta_y[:, 2:3] + dbeta_z[:, 3:4]
    
    # Energy Calculation
    energy_density = theta**2 - 0.5 * (beta_x**2 + beta_y**2 + beta_z**2)
    energy_np = energy_density.detach().numpy().flatten()
    
    # 4. Filter: We only care about where Energy > 0.01 (Where the "Engine" is)
    mask = energy_np > 0.01
    
    valid_x = X.flatten()[mask]
    valid_y = Y.flatten()[mask]
    valid_z = Z.flatten()[mask]
    valid_e = energy_np[mask]
    
    print(f"Blueprint Generated. Total Active Emitters: {len(valid_x)}")
    
    # 5. Save as CSV for Analysis
    df = pd.DataFrame({
        'x': valid_x,
        'y': valid_y,
        'z': valid_z,
        'energy_required': valid_e
    })
    df.to_csv("warp_drive_blueprint.csv", index=False)
    print("Saved 'warp_drive_blueprint.csv'")

    # 6. Save as PLY for Blender Visualization
    with open("warp_structure.ply", "w") as f:
        f.write("ply\n")
        f.write("format ascii 1.0\n")
        f.write(f"element vertex {len(valid_x)}\n")
        f.write("property float x\n")
        f.write("property float y\n")
        f.write("property float z\n")
        f.write("property uchar red\n")
        f.write("property uchar green\n")
        f.write("property uchar blue\n")
        f.write("end_header\n")
        
        for i in range(len(valid_x)):
            # Color code: Red = High Energy, Blue = Low Energy
            intensity = int(min(valid_e[i] * 200, 255))
            f.write(f"{valid_x[i]} {valid_y[i]} {valid_z[i]} {intensity} 0 {255-intensity}\n")
            
    print("Saved 'warp_structure.ply' (Open in Blender)")

if __name__ == "__main__":
    export_blueprint()