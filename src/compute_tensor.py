import torch
from core.lentz_metric import LentzMetric
from core.tensor_math import compute_einstein_tensor, energy_density_from_metric

# choose sample point
# choose sample point (torch tensor for autograd)
coords = torch.tensor([0.0, 0.1, 0.0, 0.0], requires_grad=True, dtype=torch.float64)
# extract coordinate components for metric tensor
x = coords[1]
y = coords[2]
z = coords[3]

metric = LentzMetric(radius=1.0, sigma=0.5)
# compute metric with torch inputs, returns torch tensor
g, f, r = metric.metric_tensor(x, y, z)

# ensure requires_grad for g entries by keeping them as torch

print("Metric at point:")
print(g)

G = compute_einstein_tensor(g, coords)
print("Einstein tensor G_μν at sample point:")
print(G)

rho = energy_density_from_metric(g, coords, quantum=None)
print(f"Estimated energy density (classical): {rho:.3e}")

# with quantum amplification
from core.lentz_metric import QuantumCorrections
quantum = QuantumCorrections()
quantum.field_strength = 3e6
quantum.temperature = 4
rho_q = energy_density_from_metric(g, coords, quantum)
print(f"Energy density with quantum amplification: {rho_q:.3e}")
