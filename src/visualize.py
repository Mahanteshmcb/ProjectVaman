import torch
import numpy as np
import matplotlib.pyplot as plt
from models.pinn_net import LentzWarpNetwork

def plot_verification():
    # 1. Load your trained brain
    device = torch.device("cpu")
    model = LentzWarpNetwork().to(device)
    # Ideally: model.load_state_dict(torch.load("warp_model.pth"))
    try:
        model.load_state_dict(torch.load("polished_model.pth"))
        print("Loaded 'polished_model.pth' successfully.")
    except:
        print("Warning: Could not load model file. Using random weights.")
    
    # 2. Create the Scanner (2D slice of the universe)
    # We scan a larger area to see the 'wake' of the ship
    x = np.linspace(-8, 8, 150)
    y = np.linspace(-8, 8, 150)
    X, Y = np.meshgrid(x, y)
    
    # Prepare coordinates for the AI
    coords_np = np.stack([np.zeros_like(X.flatten()), # Time t=0
                          X.flatten(), 
                          Y.flatten(), 
                          np.zeros_like(X.flatten())  # Z=0
                         ], axis=1)
    
    coords = torch.tensor(coords_np, dtype=torch.float32, requires_grad=True)
    
    # 3. Get the Data
    beta_x, beta_y, _ = model.get_metric_components(coords)
    
    # Compute Energy Density (The "Fuel")
    dbeta_x = torch.autograd.grad(beta_x, coords, torch.ones_like(beta_x), create_graph=True)[0]
    dbeta_y = torch.autograd.grad(beta_y, coords, torch.ones_like(beta_y), create_graph=True)[0]
    theta = dbeta_x[:, 1:2] + dbeta_y[:, 2:3]
    
    # Energy Calculation
    energy = theta**2 - 0.5 * (beta_x**2 + beta_y**2)
    energy_map = energy.detach().numpy().reshape(150, 150)
    
    # 4. PLOT: The "Truth" Map
    fig, ax = plt.subplots(1, 2, figsize=(16, 6))
    
    # Plot A: The Warp Field (The Shape)
    warp_mag = torch.sqrt(beta_x**2 + beta_y**2).detach().numpy().reshape(150, 150)
    c1 = ax[0].contourf(X, Y, warp_mag, levels=50, cmap='viridis')
    ax[0].set_title("Warp Field Geometry (The Bubble)")
    ax[0].plot(0, 0, 'r*', markersize=10, label='Ship')
    plt.colorbar(c1, ax=ax[0])
    
    # Plot B: The Energy Map (The Proof)
    # We mask negative values to see if they exist
    c2 = ax[1].contourf(X, Y, energy_map, levels=50, cmap='plasma')
    ax[1].set_title("Energy Density (Must be Positive!)")
    plt.colorbar(c2, ax=ax[1])
    
    print(f"Min Energy in Map: {np.min(energy_map)}")
    print(f"Max Energy in Map: {np.max(energy_map)}")
    
    if np.min(energy_map) >= -0.001:
        print("\nSUCCESS: No significant negative energy detected.")
    else:
        print("\nWARNING: Negative energy pockets detected. Refinement needed.")

    plt.show()

if __name__ == "__main__":
    plot_verification()