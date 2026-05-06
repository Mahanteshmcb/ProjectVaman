import sys, os
# add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import torch
import numpy as np
from core.lentz_metric import LentzMetric, QuantumCorrections
from core.tensor_math import compute_einstein_tensor, energy_density_from_metric


def test_shape_function_tensor():
    lm = LentzMetric(radius=1.0, sigma=2.0)
    r = torch.linspace(0, 2, 5, dtype=torch.float64)
    f = lm.shape_function(r)
    assert isinstance(f, torch.Tensor)
    # shape function should be finite and within [-10,10]
    assert torch.all(f.abs() <= 10)


def test_metric_tensor_symmetry():
    lm = LentzMetric(radius=1.0, sigma=2.0)
    g, f, r = lm.metric_tensor(0.5, 0.0, 0.0)
    assert np.allclose(g, g.T)
    assert g.shape == (4,4)


def test_quantum_amplification():
    qc = QuantumCorrections()
    qc.temperature = 77
    val = qc.coupling_amplification_total(1e6)
    assert isinstance(val, tuple)
    assert val[0] > 1.0


def test_einstein_tensor_computation():
    # use small random metric which still symmetric
    g = torch.eye(4, dtype=torch.float64, requires_grad=True)
    coords = torch.zeros(4, dtype=torch.float64, requires_grad=True)
    G = compute_einstein_tensor(g, coords)
    assert G.shape == (4,4)


def test_energy_density_quantum():
    g = torch.eye(4, dtype=torch.float64, requires_grad=True)
    coords = torch.zeros(4, dtype=torch.float64, requires_grad=True)
    qc = QuantumCorrections()
    qc.field_strength = 1e6
    qc.temperature = 4
    rho = energy_density_from_metric(g, coords, qc)
    assert isinstance(rho, torch.Tensor)


if __name__ == '__main__':
    test_shape_function_tensor()
    test_metric_tensor_symmetry()
    test_quantum_amplification()
    test_einstein_tensor_computation()
    test_energy_density_quantum()
    print("All core tests passed.")
