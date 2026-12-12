# Shared simulation interface

## Strategy encoding

- COOPERATOR = 1
- DEFECTOR = 0

Initial configurations must be non-empty
two-dimensional NumPy arrays containing only
these values.

## Running simulations

```python
from src.simulation import run_simulation

result = run_simulation(
    initial_grid=grid,
    generations=300,
    b=1.9,
    self_interaction=True,
    boundary="fixed",
    snapshot_generations=[100, 200, 300],
    show_progress=False,
)
```

The input grid is not modified by the simulation.

## Model parameters

| Parameter | Description |
|-----------|-------------|
| initial_grid | Initial lattice configuration |
| generations | Number of synchronous updates |
| b | Temptation parameter |
| self_interaction | Include self-interaction in payoffs |
| boundary | Fixed or periodic boundary conditions |
| snapshot_generations | Generations to store |
| show_progress | Display a progress bar |

## Simulation results

```python
result.generations
result.cooperation_history
result.initial_grid
result.final_grid
result.initial_cooperation
result.final_cooperation
result.grid_shape
result.snapshots
```

Generation zero corresponds to the initial configuration.

A simulation with 300 updates contains 301 cooperation
history observations.

## Summary statistics

```python
result.mean_cooperation(transient=100)
result.std_cooperation(transient=100)
result.summary(transient=100)
result.to_dataframe()
```

The transient argument specifies the first generation
included in the analysis.

For a simulation with 300 generations, transient=100
includes generations 100 through 300.

The std_cooperation method calculates temporal standard
deviation within an individual simulation.

Variability across independent simulations must be
calculated separately.

## Spatial snapshots

```python
snapshot = result.snapshots[200]

current_grid = snapshot.current
previous_grid = snapshot.previous
```

Both states are available for transition-based
visualization and spatial activity analysis.

For generation zero, the current and previous
states are identical.

## Switching fraction

```python
import numpy as np

switching_fraction = np.mean(
    snapshot.current != snapshot.previous
)
```

## Visualization

```python
import matplotlib.pyplot as plt

from src.visualization import (
    plot_snapshot,
    plot_snapshots,
    plot_cooperation_history,
    save_figure,
)

plot_snapshot(result.snapshots[200])
plt.show()

plot_snapshots(
    result,
    generations=[100, 200, 300],
)
plt.show()

plot_cooperation_history(
    result,
    transient=100,
    reference=0.317766,
)
plt.show()
```

## Exporting results

```python
result.save_csv("results/data/experiment.csv")
result.save_npz("results/data/experiment.npz")
```

The CSV file contains the cooperation history.

The NPZ file contains simulation parameters, initial
and final configurations, cooperation history, and
selected spatial snapshots.

## Important implementation decisions

We use fixed boundary conditions and self-interaction
for the main replication experiments.

Strategy updating is synchronous.

When the highest local payoff is shared by both
strategies, the current strategy is retained.

All randomness is introduced through the initial
configuration. The subsequent model dynamics are
deterministic.

The theoretical approximation of 0.317766 is a
reference for the corresponding chaotic regime,
not a universal prediction for every configuration.
