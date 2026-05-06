import torch
import torch.nn as nn
from models.pinn_net import LentzWarpNetwork 

# 1. SETUP: LOAD THE EXISTING BRAIN
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = LentzWarpNetwork().to(device)

try:
    model.load_state_dict(torch.load("best_warp_model.pth"))
    print("Loaded best_warp_model.pth for polishing...")
except:
    print("ERROR: No model found! Run train.py first.")
    exit()

# We use a very small learning rate (Fine-tuning)
optimizer = torch.optim.Adam(model.parameters(), lr=0.0005)

print(f"Project Vaman: Polishing Phase (Removing Negative Pockets) on {device}")

# 2. POLISHING LOOP
for epoch in range(2000):
    optimizer.zero_grad()
    
    # Grid: Focus intently on the center where the "Ship" is
    coords = torch.rand((500, 4), requires_grad=True, device=device) * 4 - 2
    
    # Get Geometry
    beta_x, beta_y, _ = model.get_metric_components(coords)
    
    # Derivatives (Curvature)
    dbeta_x = torch.autograd.grad(beta_x, coords, torch.ones_like(beta_x), create_graph=True)[0]
    dbeta_y = torch.autograd.grad(beta_y, coords, torch.ones_like(beta_y), create_graph=True)[0]
    
    # Second Derivatives (Smoothness Check)
    # If the second derivative is high, the curve is "jagged"
    ddbeta_x = torch.autograd.grad(dbeta_x, coords, torch.ones_like(dbeta_x), create_graph=True)[0]
    
    # Energy Calculation
    theta = dbeta_x[:, 1:2] + dbeta_y[:, 2:3]
    energy_density = theta**2 - 0.5 * (beta_x**2 + beta_y**2)
    
    # --- LOSS FUNCTIONS ---
    
    # 1. The "Sandpaper": Punish Negative Energy INTENSELY
    violation = torch.relu(-energy_density)
    loss_violation = torch.mean(violation) * 100.0 # Huge penalty
    
    # 2. The "Buffer": Punish Sharp Changes (2nd Derivative)
    loss_smoothness = torch.mean(ddbeta_x**2) * 0.01
    
    # 3. The "Anchor": Don't let the bubble disappear!
    # We want to keep the energy HIGH (positive)
    # We only reward positive energy if it's > 0 (Standard ReLU)
    positive_energy = torch.relu(energy_density)
    loss_power = -torch.mean(positive_energy) * 0.1
    
    total_loss = loss_violation + loss_smoothness + loss_power
    
    total_loss.backward()
    optimizer.step()
    
    if epoch % 100 == 0:
        min_e = torch.min(energy_density).item()
        max_e = torch.max(energy_density).item()
        
        # Save if we reduce the negative pocket
        if min_e > -0.001:
            torch.save(model.state_dict(), "polished_model.pth")
            print(f"*** POLISHED! Epoch {epoch} | Energy: [{min_e:.6f}, {max_e:.4f}] ***")
            
        print(f"Polishing Epoch {epoch} | Min Energy: {min_e:.6f} (Goal: > -0.001)")

print("Polishing Complete.")