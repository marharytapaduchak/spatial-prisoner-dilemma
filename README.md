# Spatial Prisoner's Dilemma

### Replication and Extended Analysis of Nowak & May (1992)

This project independently implements and investigates the spatial evolutionary game introduced by Martin A. Nowak and Robert M. May in *Evolutionary Games and Spatial Chaos* (1992).

The study explores how cooperation and defection evolve through local interactions on a two-dimensional lattice. It combines replication of the original model with additional computational experiments examining parameter sensitivity, spatial dynamics, initial conditions, and robustness.

The project was developed as part of the **System Analysis** course.

## Research Objectives

The main objectives are to:

- Independently implement the spatial Prisoner's Dilemma model described by Nowak and May (1992).
- Replicate the evolutionary kaleidoscope and characteristic spatial patterns.
- Reproduce different spatial dynamical regimes.
- Investigate the influence of the temptation parameter \(b\) on cooperation.
- Examine parameter sensitivity and transitions between dynamical regimes.
- Analyze the influence of lattice size and initial configurations.
- Evaluate the robustness of simulation outcomes across random seeds.
- Compare simulated behavior with the original paper and assess the success and limitations of replication.

## Model Overview

The model represents a population of agents arranged on a two-dimensional square lattice. Each agent follows one of two strategies:

- **Cooperator (C = 1):** cooperates with neighboring agents.
- **Defector (D = 0):** defects against neighboring agents.

Agents interact locally according to the Prisoner's Dilemma payoff matrix:

| Strategy | Cooperator | Defector |
|----------|------------|----------|
| **Cooperator** | 1 | 0 |
| **Defector** | b | 0 |

Here, \(b > 1\) represents the temptation to defect.

The baseline implementation uses:

- A two-dimensional square lattice.
- Moore neighborhood with eight surrounding neighbors.
- Self-interaction.
- Fixed boundary conditions.
- Synchronous strategy updating.
- Deterministic imitation of the locally highest-scoring strategy.

At each generation, agents accumulate payoffs from local interactions and update their strategies by imitating the most successful agent in their neighborhood, including themselves.

When the highest payoff is shared by both strategies, the current strategy is retained. This is an explicit implementation choice.

The model allows complex spatial patterns and population-level dynamics to emerge from simple local interaction rules.

## Team Contributions

### Daryna Shevchuk — Core Model and Spatial Replication

- Core agent-based model implementation.
- Simulation engine development.
- Model validation and automated testing.
- Spatial pattern and evolutionary kaleidoscope replication.
- Visualization of spatial dynamical regimes.
- Grid size sensitivity analysis.
- Paper review — Model Description and Methodology.

### Marharyta Paduchak — Parameter Sensitivity and Quantitative Replication

- Temptation parameter analysis.
- Cooperation dynamics across parameter values.
- Quantitative replication of the chaotic regime.
- Detailed parameter scans.
- Analysis of dynamical transitions and switching activity.
- Statistical comparison of simulation outcomes.
- Paper review — Introduction and Research Motivation.

### Viktoriya Kibereva — Initial Conditions and Robustness

- Analysis of different initial cooperation fractions.
- Comparison of random and clustered initial configurations.
- Robustness analysis across random seeds.
- Analysis of spatial clustering.
- Investigation of how initial spatial organization affects long-term cooperation.
- Paper review — Main Results, Significance, and Conclusions.


## Project Structure

```text
spatial-prisoner-dilemma/
│
├── README.md
├── requirements.txt
├── .gitignore
├── .paper_review.md
│
├── src/
│   ├── __init__.py
│   ├── model.py
│   ├── simulation.py
│   ├── visualization.py
│   ├── experiments.py
│   ├── initial_conditions.py
│   └── README.md
│
├── notebooks/
│   ├── 01_core_model.ipynb
│   ├── 02_spatial_replication.ipynb
│   ├── 03_grid_size_sensitivity.ipynb
│   ├── 04_parameter_sensitivity.ipynb
│   ├── 05_chaotic_regime.ipynb
│   ├── 06_critical_analysis.ipynb
│   └── 07_initial_conditions_and_robustness.ipynb
│
├── tests/
│   ├── test_model.py
│   └── test_simulation.py
│
├── results/
│   ├── data/
│   └── figures/
│
└── report/
    ├── report.md
    ├── part_1_results.md
    ├── part_2_results.md
    └── part_3_results.md
```

### Source Code

The `src/` directory contains reusable components shared across the project.

| File | Description |
|------|-------------|
| `model.py` | Agent interactions, payoff calculation, neighborhood structure, and strategy updating |
| `simulation.py` | Simulation execution, generation tracking, summary statistics, and data export |
| `visualization.py` | Spatial visualization, strategy transitions, and cooperation dynamics |

### Experimental Notebooks

The `notebooks/` directory contains independently organized computational experiments.

| Notebook | Description |
|----------|-------------|
| `01_core_model.ipynb` | Core model implementation and validation |
| `02_spatial_replication.ipynb` | Replication of spatial patterns and dynamical regimes |
| `03_grid_size_sensitivity.ipynb` | Investigation of lattice size sensitivity |
| `04_parameter_sensitivity.ipynb` | Analysis of cooperation under different temptation parameters |
| `05_chaotic_regime.ipynb` | Quantitative replication and statistical analysis of the chaotic regime |
| `06_critical_analysis.ipynb` | Detailed parameter scans and analysis of dynamical transitions |

### Tests

The `tests/` directory contains automated tests for the core model and simulation engine.

### Results

Simulation outputs are organized into:

- `results/data/` — numerical results and experimental configurations stored as CSV files.
- `results/figures/` — generated plots and spatial visualizations.

### Documentation

- [Paper Review](paper_review.md) — summary of the
  original study by Nowak and May (1992).
- [Technical Report](report/report.md) — consolidated
  methodology, experiments, results, and conclusions.
- [Part 1 Results](report/part_1_results.md)
- [Part 2 Results](report/part_2_results.md)
- [Part 3 Results](report/part_3_results.md)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/marharytapaduchak/spatial-prisoner-dilemma.git
cd spatial-prisoner-dilemma
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows (PowerShell):**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

The project uses Python with NumPy, SciPy, pandas, Matplotlib, Jupyter, pytest, and tqdm.

### 4. Start Jupyter

From the repository root:

```bash
jupyter notebook
```

Open the desired notebook from the `notebooks/` directory and execute its cells sequentially.

The notebooks use shared modules from `src/` and save generated data and figures to the corresponding directories under `results/`.

## Running the Model

The core simulation can be executed directly from Python.

The following example initializes a cooperative population with a single defector at its center:

```python
import numpy as np

from src.model import COOPERATOR, DEFECTOR
from src.simulation import run_simulation
from src.visualization import plot_snapshots

grid = np.full((99, 99), COOPERATOR, dtype=np.uint8)
grid[49, 49] = DEFECTOR

result = run_simulation(
    initial_grid=grid,
    generations=221,
    b=1.9,
    self_interaction=True,
    boundary="fixed",
    snapshot_generations=[30, 217, 219, 221],
)

print(result.summary(transient=100))

plot_snapshots(
    result,
    generations=[30, 217, 219, 221],
)
```

This example uses the shared simulation engine and visualization functions.

## Running Tests

Run the automated test suite from the repository root:

```bash
python -m pytest -v
```

The tests cover model behavior, payoff calculations, neighborhood interactions, strategy updates, simulation execution, and result storage.

## Reproducibility

The project is designed to support reproducible computational experiments.

- The core model is deterministic for a fixed initial configuration and set of parameters.
- Random initial configurations are generated using explicit random seeds.
- Experimental parameters are documented in the corresponding notebooks.
- Numerical outputs and visualizations are stored separately from the source code.
- Shared model components are reused across experiments to maintain consistent implementation rules.

## Reference

Nowak, M. A., & May, R. M. (1992).  
*Evolutionary Games and Spatial Chaos.*  
Nature, 359, 826–829.

https://doi.org/10.1038/359826a0
