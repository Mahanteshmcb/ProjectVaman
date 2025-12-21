import torch
import torch.nn as nn
from models.pinn_net import LentzWarpNetwork 

# 1. SETUP
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = LentzWarpNetwork().to(device)
optimizer = torch.optim.Adam(model.parameters(), lr=0.005) # Aggressive learning rate

print(f"Project Vaman: Phase 1 (Forcing Geometry) -> Phase 2 (Fixing Energy) on {device}")

# 2. TARGET SHAPE (The "Diamond" Template)
# We define a target function that looks like a Lentz Soliton
# This gives the AI a "sketch" to trace over.
def get_target_shape(coords):
    x, y = coords[:, 1:2], coords[:, 2:3]
    # Create a diamond-like blob at the center
    # Shape: exp( - ( |x| + |y| )^2 )
    r_diamond = torch.abs(x) + torch.abs(y)*1.5 
    target = 0.5 * torch.exp(-r_diamond**2) # Peak speed 0.5c
    return target

# 3. TRAINING LOOP
best_energy_score = -100.0

for epoch in range(10000):
    optimizer.zero_grad()
    
    # A. The Grid
    coords = torch.rand((500, 4), requires_grad=True, device=device) * 6 - 3
    
    # B. The Model's Guess
    beta_x, beta_y, _ = model.get_metric_components(coords)
    
    # --- PHASE 1: GEOMETRY BOOTCAMP (Epochs 0 - 2000) ---
    if epoch < 2000:
        # IGNORE PHYSICS. Just match the target shape.
        target_beta = get_target_shape(coords)
        loss_geometry = torch.mean((beta_x - target_beta)**2) 
        loss_symmetry = torch.mean((beta_y)**2) # Keep y-shift small for now
        
        total_loss = loss_geometry + loss_symmetry
        
        if epoch % 500 == 0:
            print(f"Phase 1 (Bootcamp) | Epoch {epoch} | Geometry Loss: {total_loss.item():.6f}")

    # --- PHASE 2: PHYSICS REFINEMENT (Epochs 2000+) ---
    else:
        # Now we turn on the Physics Engine.
        
        # 1. Calculate Energy
        dbeta_x = torch.autograd.grad(beta_x, coords, torch.ones_like(beta_x), create_graph=True)[0]
        dbeta_y = torch.autograd.grad(beta_y, coords, torch.ones_like(beta_y), create_graph=True)[0]
        theta = dbeta_x[:, 1:2] + dbeta_y[:, 2:3]
        
        # Energy ~ Theta^2 - 0.5*Beta^2 (Lentz Approximation)
        energy_density = theta**2 - 0.5 * (beta_x**2 + beta_y**2)
        
        # 2. The Constraints
        # A. POSITIVE ENERGY RULE (The main goal)
        violation = torch.relu(-energy_density)
        loss_energy = torch.mean(violation) * 20.0 
        
        # B. HOLD THE LINE (Don't let the shape dissolve!)
        # We compare current shape to the "Target" we learned in Phase 1
        # But we allow it to flex slightly to fix energy
        target_beta = get_target_shape(coords)
        loss_structure = torch.mean((beta_x - target_beta)**2) * 0.5
        
        total_loss = loss_energy + loss_structure
        
        # TRACKING
        if epoch % 100 == 0:
            max_e = torch.max(energy_density).item()
            min_e = torch.min(energy_density).item()
            
            # Save if we have a solid bubble (Min energy is small negative, Max is high positive)
            if min_e > -0.01 and max_e > 0.05:
                torch.save(model.state_dict(), "best_warp_model.pth")
                print(f"*** SAVED at Epoch {epoch} | Energy: [{min_e:.4f}, {max_e:.4f}] ***")
            
            print(f"Phase 2 (Physics) | Epoch {epoch} | Loss: {total_loss.item():.5f} | Energy Range: [{min_e:.4f}, {max_e:.4f}]")

    total_loss.backward()
    optimizer.step()

print("Training Complete.")