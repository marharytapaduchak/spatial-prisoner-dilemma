# Spatial prisoner's dilemma

## Replication and extended analysis of Nowak & May (1992)

We independently implement and investigate the spatial
evolutionary game introduced by Martin A. Nowak and
Robert M. May in their paper "Evolutionary games and
spatial chaos" (1992).

The project combines replication of the original
scientific results with additional computational
experiments.

## Research objectives

- Independently implement the original spatial model.
- Replicate the evolutionary kaleidoscope.
- Reproduce relatively static and chaotic spatial regimes.
- Quantitatively compare the results with the original paper.
- Investigate lattice size sensitivity.
- Analyze temptation parameter sensitivity.
- Investigate initial conditions and robustness across seeds.
- Analyze spatial clustering and strategy transitions.

## Model specification

The model uses:

- A two-dimensional square lattice.
- Cooperators (C = 1) and defectors (D = 0).
- Moore neighborhood.
- Self-interaction.
- Fixed boundary conditions for the main replication.
- Synchronous strategy updating.
- Deterministic tie-breaking.

The payoff matrix is defined by R = 1, T = b,
and S = P = 0.

## Project structure

```text
src/
    model.py
    simulation.py
    visualization.py

notebooks/
    01_core_model.ipynb
    02_spatial_replication.ipynb
    03_grid_size_sensitivity.ipynb

tests/
    test_model.py
    test_simulation.py

results/
    data/
    figures/

report/
    person_1_results.md

presentation/
```

## Installation

We recommend using a dedicated Python virtual environment.

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Register the Jupyter kernel:

```bash
python -m ipykernel install --user --name spatial-pd --display-name "Python (Spatial PD)"
```

## Running the tests

```bash
python -m pytest -v
```

The current test suite contains 78 automated tests
covering the core model and simulation engine.

## Running a simulation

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

## Experimental notebooks

### Core model

`01_core_model.ipynb`

We implement and validate the core mathematical model,
simulation engine, and result storage.

### Spatial pattern replication

`02_spatial_replication.ipynb`

We reproduce the evolutionary kaleidoscope and the
relatively static and chaotic spatial regimes reported
in Figures 1 and 3 of the original paper.

### Grid size sensitivity

`03_grid_size_sensitivity.ipynb`

We perform 30 independent simulations to investigate
finite-size effects and variability across random seeds.

## Main results

### Spatial pattern replication

| Experiment | Mean cooperation | Relative error |
|------------|-----------------:|---------------:|
| Evolutionary kaleidoscope | 0.316248 | 0.48% |
| Random chaotic regime | 0.319866 | 0.66% |

The theoretical approximation is approximately 0.317766.

![Evolutionary kaleidoscope](results/figures/figure_3_kaleidoscope_replication.png)

### Spatial dynamical regimes

The relatively static regime produces a mean cooperation
fraction of 0.741598.

The chaotic regime exhibits approximately 8.81 times
higher mean switching activity.

![Spatial regimes](results/figures/figure_1_spatial_replication.png)

### Grid size sensitivity

| Lattice size | Mean cooperation | Relative error |
|--------------|-----------------:|---------------:|
| 49x49 | 0.333159 | 4.84% |
| 99x99 | 0.325098 | 2.31% |
| 199x199 | 0.320213 | 0.77% |

![Grid size sensitivity](results/figures/mean_cooperation_vs_grid_size.png)

## Team contributions

### Person 1 — Core model and spatial pattern replication

- Core model implementation
- Simulation engine
- Model validation and unit testing
- Four-color visualization
- Evolutionary kaleidoscope replication
- Spatial regime replication
- Grid size sensitivity

Status: Completed.

### Person 2 — Parameter sensitivity and quantitative replication

- Temptation parameter analysis
- Chaotic regime replication
- Critical parameter analysis
- Quantitative comparison

### Person 3 — Initial conditions and robustness analysis

- Initial cooperation fraction
- Random versus clustered configurations
- Robustness across random seeds
- Spatial clustering analysis

## Reproducibility

The core model is deterministic for a given initial
configuration and model parameters.

Random initial configurations are generated using
explicit random seeds.

The notebooks document the experimental parameters,
analysis intervals, and implementation decisions.

Numerical results and figures are stored in the
results directory.

## Reference

Nowak, M. A., & May, R. M. (1992).
Evolutionary games and spatial chaos.
Nature, 359, 826-829.

https://doi.org/10.1038/359826a0
