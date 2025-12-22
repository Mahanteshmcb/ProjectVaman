### Installation & Running

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd ProjectVaman
   ```

2. **Set up Python environment:**
   ```bash
   conda create -n Vaman python=3.11
   conda activate Vaman
   pip install -r requirements.txt  # (Or reinstall your packages)

# PROJECT VAMAN: Dielectric Lentz Soliton Drive
### *Propellant-less Propulsion via High-Voltage Electro-Gravitic Coupling*

![Project Status](https://img.shields.io/badge/Status-Digital%20Twin%20Validated-brightgreen)
![Physics](https://img.shields.io/badge/Physics-Lentz%20Soliton-blue)
![Energy](https://img.shields.io/badge/Energy-Positive%20Definite-success)

**Principal Investigator:** Mahantesh  
**Current Phase:** Phase 14 (Funding & Physical Prototyping)

---

## 🚀 Abstract
Project Vaman is an open-source research initiative to engineer a sub-luminal warp drive based on the **Lentz Soliton** solution to Einstein's Field Equations. Unlike the Alcubierre metric, the Lentz metric satisfies the **Weak Energy Condition (WEC)**, theoretically allowing for warp bubble formation using only positive energy densities.

This repository contains the **Digital Twin** source code that successfully validated the drive's physics, energy budget, and structural integrity in a virtual environment (Phases 9-13).

---

## 🔬 Core Technology
The drive does not use propellant. It generates thrust by manipulating spacetime curvature ($G_{\mu\nu}$) using high-frequency electromagnetic fields inside high-K dielectric materials.

| Component | Specification | Function |
| :--- | :--- | :--- |
| **Geometry** | Hyperbolic Lentz Soliton | Warps space without negative mass. |
| **Coupling Material** | Barium Titanate (BaTiO₃) | Converts Electric Field ($E$) $\rightarrow$ Gravity ($G_{\mu\nu}$). |
| **Frequency** | 40 GHz (Microwave) | Induces high-density stress-energy tensor. |
| **Hull Material** | Graphene / CNT Composite | Withstands 34 GPa tidal shear forces. |

---

## 📂 Repository Structure

```bash
ProjectVaman/
├── core/
│   ├── tensor_math.py       # Einstein Field Equation solver (PyTorch)
│   └── metric_solver.py     # Lentz Geometry generator
├── simulations/
│   ├── phase9_coupling.py   # Proof of Electro-Gravitic Coupling (Voltage -> Gravity)
│   ├── phase10_optim.py     # AI Energy Minimization (pinn_net.py)
│   ├── phase11_interfer.py  # Virtual Interferometer (Laser Phase Shift Test)
│   ├── phase12_stress.py    # Finite Element Analysis (Hull Survival)
│   └── phase13_flight.py    # Earth-Mars Mission Simulator
├── models/
│   └── pinn_net.py          # Physics-Informed Neural Network for shape optimization
└── reports/
    └── Vaman_Technical_Report.pdf  # Full White Paper


📊 Validated Simulation Results (Phases 9-13)✅ Phase 9: Electro-Gravitic CouplingObjective: Prove electricity can generate gravity.Result: Simulating a 10 MV/m field inside a Dielectric Resonator yielded a non-zero Poynting Vector, successfully sourcing the Stress-Energy Tensor ($T_{00}$).✅ Phase 10: Energy OptimizationObjective: Reduce energy requirements from "Solar Mass" to "Reactor Viable".Result: AI Optimization found a "Zero-Point" geometric efficiency at Radius=1.0m and Sigma=1.0.✅ Phase 11: The Interferometer TestObjective: Detect space warping using light.Result: A simulated HeNe Laser (633nm) exhibited a measurable Phase Shift when passing through the active field, confirming FTL refractive index properties.✅ Phase 12: Structural IntegrityObjective: Survive the tidal forces.Result: 7075-T6 Aluminum failed (yield). Carbon Nanotube (CNT) Composites were validated to survive the 34 GPa shear stress.🛠️ Installation & UsagePrerequisites:Python 3.8+PyTorch, NumPy, Matplotlib, SciPyBash# Clone the repository
git clone [https://github.com/YourUsername/ProjectVaman.git](https://github.com/YourUsername/ProjectVaman.git)
cd ProjectVaman

# Install dependencies
pip install -r requirements.txt

# Run the Phase 9 Coupling Proof
python simulations/phase9_coupling.py

# Run the Mission Simulation
python simulations/phase13_flight.py
🔮 Roadmap[x] Phase 1-8: Mathematical Formulation & Geometry.[x] Phase 9-13: Digital Twin Validation (Completed Dec 2025).[ ] Phase 14: Peer Review & Grant Funding.[ ] Phase 15: Physical Interferometer Construction (Lab Bench Test).⚠️ DisclaimerThis project is currently in the Theoretical & Computational Validation stage. While the math respects General Relativity, physical implementation requires materials and energy densities at the edge of modern engineering. Do not attempt to build High-Voltage RF devices without professional supervision.© 2025 Project Vaman | Ad Astra Per Aspera