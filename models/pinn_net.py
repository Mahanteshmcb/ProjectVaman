import torch
import torch.nn as nn

class LentzWarpNetwork(nn.Module):
    def __init__(self):
        super().__init__()
        # INPUT: Space-time coordinates (t, x, y, z)
        # OUTPUT: 1 value (Shift Potential Psi)
        # We use a deeper network because the Lentz shape is complex (fractal-like edges)
        self.net = nn.Sequential(
            nn.Linear(4, 64),
            nn.SiLU(), # SiLU (Swish) is better for physics than Tanh
            nn.Linear(64, 64),
            nn.SiLU(),
            nn.Linear(64, 64),
            nn.SiLU(),
            nn.Linear(64, 1) 
        )

    def forward(self, coords):
        return self.net(coords)

    def get_metric_components(self, coords, velocity_s=0.5):
        """
        Derives the Shift Vector from the Potential Psi.
        Lentz Metric: Shift vector beta is derived from hyperbolic relations.
        """
        psi = self.forward(coords)
        
        # Calculate gradients (The "Slope" of the potential)
        # We need dPsi/dx, dPsi/dy, dPsi/dz
        grad_psi = torch.autograd.grad(psi, coords, torch.ones_like(psi), create_graph=True)[0]
        dpsi_dx = grad_psi[:, 1:2]
        dpsi_dy = grad_psi[:, 2:3]
        dpsi_dz = grad_psi[:, 3:4]
        
        # LENTZ RELATION (Simplified for simulation):
        # In Lentz's paper, Beta_x and Beta_y are related hyperbolically.
        # This relationship is what allows Positive Energy.
        
        beta_x = dpsi_dy # Cross-term relation
        beta_y = dpsi_dx 
        beta_z = 0 * dpsi_dz # Simplified 2D slice for now
        
        return beta_x, beta_y, beta_z