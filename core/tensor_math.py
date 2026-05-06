import torch

def get_inverse_metric(g):
    """Inverts the 4x4 metric tensor matrix."""
    return torch.inverse(g)

def compute_christoffel_symbols(g, coords):
    """
    Calculates Christoffel Symbols (The 'force' of gravity).
    Formula: Γ^k_ij = 0.5 * g^kl * (∂_i g_jl + ∂_j g_il - ∂_l g_ij)
    """
    g_inv = get_inverse_metric(g)
    rows, cols = g.shape
    
    # We need derivatives of the metric with respect to coordinates (t, x, y, z)
    # This loop calculates ∂_k g_ij using Autograd
    dg = torch.zeros((4, 4, 4), device=g.device)
    for i in range(4):
        for j in range(4):
            grad = torch.autograd.grad(g[i, j], coords, create_graph=True, retain_graph=True, allow_unused=True)[0]
            if grad is None:
                grad = torch.zeros_like(coords)
            dg[:, i, j] = grad

    # Compute Christoffel symbols
    gamma = torch.zeros((4, 4, 4), device=g.device)
    for k in range(4):
        for i in range(4):
            for j in range(4):
                sum_term = 0
                for l in range(4):
                    sum_term += 0.5 * g_inv[k, l] * (dg[i, j, l] + dg[j, i, l] - dg[l, i, j])
                gamma[k, i, j] = sum_term
    
    return gamma

def compute_einstein_tensor(g, coords):
    """
    Calculates the full Einstein Tensor G_{\mu\nu} using automatic differentiation.
    Returns a (4,4) tensor representing G = R - 1/2 g R_scalar.
    """
    gamma = compute_christoffel_symbols(g, coords)

    # Compute Riemann curvature tensor R^rho_{\sigma\mu\nu}
    # R^rho_{\sigma\mu\nu} = \partial_\mu \Gamma^rho_{\nu\sigma} - \partial_\nu \Gamma^rho_{\mu\sigma}
    #                                + \Gamma^rho_{\mu\lambda} \Gamma^\lambda_{\nu\sigma} - \Gamma^rho_{\nu\lambda} \Gamma^\lambda_{\mu\sigma}
    Riemann = torch.zeros((4, 4, 4, 4), device=g.device)
    for rho in range(4):
        for sigma in range(4):
            for mu in range(4):
                for nu in range(4):
                    # partial_mu Gamma^rho_{nu sigma}
                    d1 = torch.autograd.grad(gamma[rho, nu, sigma], coords[mu], retain_graph=True, create_graph=True, allow_unused=True)[0]
                    # partial_nu Gamma^rho_{mu sigma}
                    d2 = torch.autograd.grad(gamma[rho, mu, sigma], coords[nu], retain_graph=True, create_graph=True, allow_unused=True)[0]
                    if d1 is None:
                        d1 = torch.tensor(0.0, dtype=torch.float64)
                    if d2 is None:
                        d2 = torch.tensor(0.0, dtype=torch.float64)
                    term1 = d1 - d2
                    term2 = 0
                    for lam in range(4):
                        term2 += gamma[rho, mu, lam] * gamma[lam, nu, sigma] - gamma[rho, nu, lam] * gamma[lam, mu, sigma]
                    Riemann[rho, sigma, mu, nu] = term1 + term2

    # Ricci tensor R_{\mu\nu} = R^\rho_{\mu\rho\nu}
    Ricci = torch.zeros((4, 4), device=g.device, dtype=g.dtype)
    for mu in range(4):
        for nu in range(4):
            Ricci[mu, nu] = Riemann[:, mu, :, nu].diag().sum().to(g.dtype)

    # Scalar curvature R = g^{\mu\nu} R_{\mu\nu}
    g_inv = get_inverse_metric(g).to(g.dtype)
    R_scalar = torch.einsum('ij,ij->', g_inv, Ricci)

    # Einstein tensor G_{\mu\nu} = R_{\mu\nu} - 1/2 g_{\mu\nu} R_scalar
    G = Ricci - 0.5 * g * R_scalar
    return G


def energy_density_from_metric(g, coords, quantum=None):
    """Estimate the energy density (T_00) required to produce metric `g`.

    If a `quantum` object with `coupling_amplification_total` is provided, the
    classical coupling constant is scaled accordingly.
    """
    G = compute_einstein_tensor(g, coords)
    # using c = 1 units for simplicity, T = (c^4/8\pi G) G
    kappa = 8 * torch.pi * 6.67430e-11 / (299792458**4)
    if quantum is not None:
        # apply amplification factor
        E_field = quantum.field_strength if hasattr(quantum, 'field_strength') else 0
        ampl_tuple = quantum.coupling_amplification_total(E_field)
        # coupling_amplification_total returns (A_total, A_res, A_qed, A_casimir)
        A_total = ampl_tuple[0] if isinstance(ampl_tuple, (list, tuple)) else ampl_tuple
        kappa *= A_total
    # energy density = T_00 = (c^4 / 8πG) G_00 / c^2 ≈ (1/kappa) * G_00
    rho = G[0, 0] / kappa
    return rho


def optimize_metric_params(initial_R, initial_sigma, coords, quantum=None, lr=1e-3, steps=1000):
    """Gradient-based optimization of bubble radius R and steepness sigma.

    Uses the Lentz shape function curvature as a surrogate loss.
    Minimizing the mean squared second derivative of the shape reduces
    the required energy density and indirectly optimizes the warp bubble.

    Args:
        initial_R (float): starting bubble radius
        initial_sigma (float): starting steepness
        coords (torch.Tensor): 1‑D positions at which to evaluate
        quantum: unused here (kept for API compatibility)
        lr (float): learning rate
        steps (int): number of gradient steps

    Returns:
        (R_opt, sigma_opt, final_loss)
    """
    R = torch.tensor(initial_R, dtype=torch.float64, requires_grad=True)
    sigma = torch.tensor(initial_sigma, dtype=torch.float64, requires_grad=True)
    optimizer = torch.optim.Adam([R, sigma], lr=lr)

    from core.lentz_metric import LentzMetric
    for step in range(steps):
        optimizer.zero_grad()
        metric_obj = LentzMetric(radius=R, sigma=sigma)
        # compute shape values at coords
        f_vals = metric_obj.shape_function(coords)
        # second derivative via finite difference (uniform spacing)
        spacing = coords[1] - coords[0]
        d2f = torch.diff(f_vals, n=2) / (spacing**2)
        loss = torch.mean(d2f**2)
        loss.backward()
        optimizer.step()
        R.data.clamp_(0.1, 1000.0)
        sigma.data.clamp_(0.001, 10.0)
    return R.detach().item(), sigma.detach().item(), loss.detach().item()
