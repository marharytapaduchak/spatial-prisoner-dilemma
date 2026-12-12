# Core model and spatial pattern replication

## 1. Model implementation

We independently implemented the spatial evolutionary
game introduced by Nowak and May (1992).

The population is represented by a two-dimensional
square lattice, where each agent follows one of two
strategies: cooperation or defection.

Agents interact with their Moore neighborhood and
themselves. The payoff matrix is defined by R = 1,
T = b, and S = P = 0, where b represents the
temptation to defect.

At each generation, every agent adopts the strategy
of the highest-scoring player in its local neighborhood,
including itself.

We use synchronous strategy updating and fixed boundary
conditions to reproduce the experiments presented in
the original paper.

When cooperators and defectors share the highest local
payoff, we retain the current strategy. This deterministic
tie-breaking rule is an explicit implementation decision.

The model is implemented using vectorized NumPy operations
and SciPy filters. We separate the core model, simulation
engine, and visualization functions into reusable modules.

## 2. Model validation

We validate our implementation using 78 automated
test cases covering the core model and simulation engine.

To verify the vectorized implementation, we develop an
independent reference implementation based on explicit
Python loops.

We compare both implementations across 48 parameter
configurations and five consecutive generations per
configuration, resulting in 240 generation-level
comparisons.

All automated tests pass successfully.

The validation confirms the consistency of payoff
calculation, neighborhood selection, boundary conditions,
self-interaction, synchronous updating, tie-breaking,
and simulation result storage.

## 3. Evolutionary kaleidoscope replication

We reproduce Figure 3 of the original paper using
a 99x99 lattice initialized with a single central
defector surrounded by cooperators.

We set b = 1.9 and reproduce the spatial configurations
at generations 30, 217, 219, and 221.

![Evolutionary kaleidoscope replication](../results/figures/figure_3_kaleidoscope_replication.png)

The resulting spatial patterns show strong qualitative
agreement with the original figures.

We verify that horizontal, vertical, diagonal, and
rotational symmetry is preserved in all examined
configurations.

We also reproduce the propagation of the spatial
pattern to the lattice boundary at generation 49,
as reported in the original paper.

We extend the simulation to 2000 generations and
calculate the mean cooperation fraction over
generations 300 through 2000.

The observed mean cooperation is 0.316248, compared
with the theoretical approximation of 0.317766.

The absolute difference is approximately 0.001518,
corresponding to a relative error of approximately
0.48%.

![Kaleidoscope cooperation history](../results/figures/kaleidoscope_cooperation_history.png)

These results demonstrate strong qualitative and
quantitative agreement with the main characteristics
of the evolutionary kaleidoscope.

## 4. Spatial dynamical regimes

We reproduce Figure 1 of the original paper using
a 200x200 lattice initialized with 90% cooperators
and 10% defectors.

We compare two temptation parameter values:

- b = 1.77 for the relatively static regime.
- b = 1.9 for the chaotic regime.

Both simulations start from the same random initial
configuration and run for 300 generations.

We visualize the spatial configurations at generation
200, corresponding to Figure 1 of the original paper.

![Spatial regime replication](../results/figures/figure_1_spatial_replication.png)

The relatively static regime produces predominantly
cooperative regions with relatively persistent
defector structures.

The chaotic regime produces dynamically changing
spatial structures with more frequent local strategy
transitions.

We calculate summary statistics over generations
100 through 300.

| Metric | Relatively static | Chaotic |
|--------|------------------:|--------:|
| Mean cooperation | 0.741598 | 0.319866 |
| Temporal standard deviation | 0.000705 | 0.008590 |
| Mean switching fraction | 0.027184 | 0.239562 |

The mean cooperation in the relatively static regime
falls within the range of 0.7 to 0.95 reported in
the original paper.

The mean cooperation in the chaotic regime differs
from the theoretical approximation by approximately
0.66%.

We additionally introduce the switching fraction,
which measures the proportion of agents changing
their strategies between consecutive generations.

The mean switching fraction is approximately 8.81
times higher in the chaotic regime.

This provides additional quantitative evidence of
the difference in spatial activity between the two
regimes, although it does not constitute a formal
mathematical demonstration of chaos.

![Cooperation dynamics](../results/figures/spatial_regime_cooperation_history.png)

## 5. Grid size sensitivity

As an extension of the original study, we investigate
the influence of lattice size on long-term cooperation
and spatial dynamics.

We compare three lattice sizes: 49x49, 99x99, and
199x199.

For each size, we perform ten independent simulations
with different random seeds, resulting in 30 runs.

All simulations use b = 1.9, approximately 90%
initial cooperation, fixed boundary conditions,
and 300 generations.

We calculate long-term statistics over generations
100 through 300.

| Lattice size | Mean cooperation | Std across seeds | Relative error |
|--------------|-----------------:|-----------------:|---------------:|
| 49x49 | 0.333159 | 0.005526 | 4.84% |
| 99x99 | 0.325098 | 0.002092 | 2.31% |
| 199x199 | 0.320213 | 0.001075 | 0.77% |

![Mean cooperation versus lattice size](../results/figures/mean_cooperation_vs_grid_size.png)

Within the investigated configurations, increasing
the lattice size improves agreement with the
theoretical approximation.

The absolute approximation error decreases by
84.10% between the smallest and largest lattices.

The standard deviation across independent runs
decreases by 80.54%.

We also observe a reduction in temporal variability
within individual simulations.

However, local strategy activity remains relatively
high for all investigated lattice sizes.

![Spatial patterns across lattice sizes](../results/figures/grid_size_spatial_comparison.png)

These findings indicate that more stable global
cooperation estimates do not necessarily imply
the disappearance of local strategy transitions.

The decreasing fraction of boundary cells provides
one possible explanation for the observed size
dependence. However, our experiment does not isolate
boundary effects from other finite-size effects.

## 6. Replication summary

| Original result | Our result | Agreement |
|-----------------|------------|-----------|
| Evolutionary kaleidoscope | Four reproduced spatial patterns | Qualitative |
| Spatial symmetry | Preserved in tested configurations | Confirmed |
| Boundary propagation at generation 49 | Generation 49 | Exact |
| Kaleidoscope cooperation near 0.318 | 0.316248 | Relative error: 0.48% |
| Static-regime cooperation between 0.7 and 0.95 | 0.741598 | Within range |
| Chaotic-regime cooperation near 0.318 | 0.319866 | Relative error: 0.66% |

## 7. Limitations

Our implementation uses a documented deterministic
tie-breaking rule because the original paper does
not explicitly specify the treatment of ties
between different strategies.

The original random initial configurations are
unavailable, so we do not claim pixel-identical
replication of Figure 1.

The grid size experiment considers only three
lattice sizes, ten random seeds per size, and
one temptation parameter value.

All experiments use finite lattices and finite
observation periods.

The observed agreement with the theoretical
approximation does not establish convergence in
the infinite-lattice limit.

## 8. Conclusions

We successfully implemented and validated an
independent agent-based model of the spatial
prisoner's dilemma.

Our results reproduce the main spatial phenomena
described by Nowak and May (1992), including the
evolutionary kaleidoscope, preservation of spatial
symmetry, and the emergence of qualitatively
different spatial dynamical regimes.

Both investigated chaotic-regime experiments
produce mean cooperation fractions close to the
theoretical approximation of 0.317766, with
relative differences below 1%.

Our additional analysis demonstrates substantial
differences in local strategy activity between
the relatively static and chaotic regimes.

The grid size sensitivity experiment suggests
that larger lattices provide more consistent
long-term cooperation estimates and closer
agreement with the theoretical approximation
under the investigated conditions.

Overall, our results provide strong evidence
that the independently implemented model
reproduces the main spatial dynamics and
cooperation behavior reported in the original
paper.

## Reference

Nowak, M. A., & May, R. M. (1992).
Evolutionary games and spatial chaos.
Nature, 359, 826-829.
https://doi.org/10.1038/359826a0
