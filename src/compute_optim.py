import torch
import numpy as np
from core.tensor_math import optimize_metric_params
from core.lentz_metric import QuantumCorrections

# configure coordinates grid for evaluation (simple 1D radial slice)
coords = torch.linspace(-2.0, 2.0, steps=100, requires_grad=True)

# quantum couplings
quantum = QuantumCorrections()
quantum.field_strength = 3e6  # V/m
quantum.temperature = 4  # K

print("Running optimization of metric parameters...")
R_opt, sigma_opt, rho_final = optimize_metric_params(
    initial_R=120.0,
    initial_sigma=0.1,
    coords=coords,
    quantum=quantum,
    lr=1e-2,
    steps=500
)

print(f"Optimized R = {R_opt:.3f}, sigma = {sigma_opt:.5f}")
print(f"Final average energy density: {np.mean(rho_final):.3e} (kg/m^3 equivalent)")

# Additional diagnostic: compute amplification factor
amp_tuple = quantum.coupling_amplification_total(quantum.field_strength)
A_total = amp_tuple[0] if isinstance(amp_tuple, (list, tuple)) else amp_tuple
print(f"Quantum amplification factor used during optimization: {A_total:.2e}")

# save to file for later reference
with open("optimization_result.txt", "w") as f:
    f.write(f"R_opt={R_opt}\n")
    f.write(f"sigma_opt={sigma_opt}\n")
    f.write(f"rho_mean={np.mean(rho_final)}\n")
    f.write(f"amplification={A_total}\n")

print("Optimization complete; results saved to optimization_result.txt")
