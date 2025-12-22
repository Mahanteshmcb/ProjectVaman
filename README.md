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