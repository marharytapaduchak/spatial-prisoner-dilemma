# Core model, spatial pattern replication, and lattice size sensitivity

## 1. Research objectives and experimental setup

We independently implemented the spatial evolutionary game introduced by Nowak and May (1992). Our objectives were to (1) implement and validate the mathematical model, (2) reproduce the evolutionary kaleidoscope and the two spatial regimes illustrated in Figures 3 and 1, respectively, and (3) investigate the effects of lattice size on cooperation and spatial activity.

We represent the population as a two-dimensional lattice with binary strategies ($C=1$, $D=0$). Agents interact with their eight Moore neighbors and themselves, with fewer interactions at fixed boundaries. The payoff parameters are $R=1$, $T=b$, and $S=P=0$, where $b>1$ represents the temptation to defect. If $k_i(t)$ is the number of cooperators in the interaction neighborhood of agent $i$, including its own site, its total payoff is

$$
P_i(t)=\begin{cases}
k_i(t), & s_i(t)=C,\\
bk_i(t), & s_i(t)=D.
\end{cases}
$$

Each agent adopts the strategy of a highest-scoring player in its local neighborhood, including itself. We calculate all payoffs before updating any strategy, ensuring synchronous evolution. If both strategies attain the same maximum local payoff, we retain the agent's current strategy. This deterministic tie-breaking rule is our explicit implementation choice, rather than a rule specified in the original paper.

We use the theoretical reference $f_C^*=12\ln(2)-8\approx0.317766$ for the corresponding chaotic regime. We measure cooperation as the proportion of agents playing $C$ and define the switching fraction as

$$
a(t)=\frac{1}{N}\sum_{i=1}^{N}\mathbf{1}[s_i(t)\ne s_i(t-1)].
$$

The latter measures local strategy changes, not mathematical chaos. For time-averaged statistics, we use explicitly defined inclusive post-transient windows. The experiments are documented in `notebooks/01_core_model.ipynb`, `notebooks/02_spatial_replication.ipynb`, and `notebooks/03_grid_size_sensitivity.ipynb`. Figures and numerical outputs are stored under `results/figures/` and `results/data/`.

## 2. Independent implementation and validation

We implemented the model in Python using vectorized NumPy operations and SciPy filters. The shared architecture separates payoff calculation and strategy updates (`src/model.py`), experimental execution and result storage (`src/simulation.py`), and visualization (`src/visualization.py`). The simulation engine records the cooperation fraction from generation zero onward and stores selected consecutive lattice states.

To validate the optimized implementation, we developed an independent reference implementation based on explicit Python loops. We compared payoffs and updated lattice configurations for 48 combinations of temptation values, boundary conditions, self-interaction settings, and random initializations, using five successive generations per configuration.

| Validation component | Result |
|---|---:|
| Core model tests | 67 passed |
| Simulation engine tests | 11 passed |
| Total automated tests | **78/78 passed** |
| Reference comparison configurations | 48 |
| Generation-level comparisons | 240 |

The tests cover payoff calculation, neighborhood selection, boundary conditions, synchronous updating, tie-breaking, deterministic behavior, generation indexing, summary statistics, and data export. These checks support implementation correctness under the specified rules; they do not independently establish replication of the scientific findings.

We also reproduced the four-color visualization convention of the original paper: blue for $C\to C$, red for $D\to D$, yellow for $C\to D$, and green for $D\to C$. The colors encode transitions rather than additional strategies. At generation zero, the previous state is set equal to the initial state for visualization purposes.

## 3. Evolutionary kaleidoscope replication

We reproduced Figure 3 using a $99\times99$ lattice containing one central defector and 9,800 cooperators. We selected $b=1.9$, within the original interval $1.8<b<2$, and used fixed boundaries and self-interaction. Because the initialization is specified deterministically, no random seed is required.

![Evolutionary kaleidoscope replication at generations 30, 217, 219, and 221](../results/figures/figure_3_kaleidoscope_replication.png)

The four reproduced configurations exhibited strong qualitative agreement with the original figure. We verified horizontal and vertical reflection, diagonal reflection, and rotational symmetry in all four examined configurations. We also found no boundary defectors at generation 48 and 276 boundary defectors at generation 49, consistent with the reported propagation time.

| Generation | Cooperators | Defectors | Cooperation fraction | Switching fraction |
|---:|---:|---:|---:|---:|
| 30 | 7,364 | 2,437 | 0.751352 | 0.131007 |
| 217 | 3,920 | 5,881 | 0.399959 | 0.276298 |
| 219 | 3,528 | 6,273 | 0.359963 | 0.248546 |
| 221 | 3,440 | 6,361 | 0.350985 | 0.282012 |

These statistics describe our reproduced configurations; the paper does not provide matching numerical counts for each panel.

![Propagation to the lattice boundary](../results/figures/kaleidoscope_boundary_propagation.png)

### 3.1 Long-term cooperation and transient sensitivity

We extended the finite-lattice simulation to 2,000 generations and computed summary statistics over generations 300–2000, inclusive.

| Statistic | Result |
|---|---:|
| Mean cooperation | **0.316248** |
| Temporal standard deviation | 0.049472 |
| Reference approximation | 0.317766 |
| Absolute difference | 0.001518 |
| Relative difference | **0.48%** |

![Long-term cooperation in the evolutionary kaleidoscope](../results/figures/kaleidoscope_cooperation_history.png)

To examine sensitivity to the selected transient, we recalculated the mean using starting generations 100, 200, 300, 500, and 1,000. The resulting means ranged from 0.315079 to 0.319622. All remained close to the reference. We retained the original analysis window rather than selecting the window yielding the smallest difference.

![Sensitivity to the transient period](../results/figures/kaleidoscope_transient_sensitivity.png)

The result provides close numerical agreement with the paper's approximation, although our finite-lattice temporal average is not identical to the growing-region calculation in Figure 2b. Visual agreement is qualitative; we did not conduct a pixel-by-pixel comparison with the printed figure.

## 4. Replication of spatial dynamical regimes

We reproduced Figure 1 using a $200\times200$ lattice initialized with exactly 90% cooperators and 10% defectors. We sampled 4,000 defector positions without replacement using seed 42 and reused the identical initial lattice for both simulations. We set $b=1.77$ for the relatively static regime and $b=1.9$ for the chaotic regime. Both simulations lasted 300 generations; snapshots at generation 200 correspond to the original figure.

![Replication of the relatively static and chaotic spatial regimes](../results/figures/figure_1_spatial_replication.png)

The relatively static regime exhibited predominantly cooperative regions separated by persistent defective structures. The chaotic regime exhibited more irregular spatial organization and frequent changes in strategy. We compared cooperation and switching statistics over generations 100–300, inclusive.

| Metric | Relatively static ($b=1.77$) | Chaotic ($b=1.9$) |
|---|---:|---:|
| Cooperation at generation 200 | 0.742600 | 0.329675 |
| Final cooperation | 0.741975 | 0.321025 |
| Mean cooperation | **0.741598** | **0.319866** |
| Temporal standard deviation | 0.000705 | 0.008590 |
| Switching at generation 200 | 0.027675 | 0.241825 |
| Mean switching fraction | **0.027184** | **0.239562** |

![Cooperation trajectories in both spatial regimes](../results/figures/spatial_regime_cooperation_history.png)

The relatively static mean falls within the range 0.70–0.95 reported in the original paper. The chaotic-regime mean differs from the reference approximation by 0.002100, or approximately 0.66% in relative terms. The mean switching fraction is approximately 8.81 times higher in the chaotic regime.

![Quantitative comparison of spatial regimes](../results/figures/spatial_regime_quantitative_comparison.png)

These results demonstrate that changing only the temptation parameter can substantially alter both the global cooperation level and local strategy activity under the tested configuration. Because the original random lattice is unavailable, the spatial comparison is qualitative rather than pixel-identical. This paired experiment uses one initial configuration; between-seed reproducibility is addressed separately in the team's parameter analysis.

## 5. Lattice size sensitivity

As an extension, we investigated whether lattice size affects long-term cooperation estimates, variability across initial configurations, and spatial activity. We considered square lattices with side lengths 49, 99, and 199. For each size, we generated ten random initial configurations using seeds 0–9 and approximately 90% initial cooperation, resulting in 30 simulations. We fixed $b=1.9$, used fixed boundaries and self-interaction, and ran each simulation for 300 generations.

### 5.1 Long-term cooperation and between-run variability

For each run, we calculated the mean cooperation fraction over generations 100–300, inclusive. We then aggregated the ten run-level means for each lattice size, using their sample standard deviation to quantify variability across seeds.

| Lattice size | Mean cooperation | SD across seeds | Mean temporal SD | Relative difference |
|---|---:|---:|---:|---:|
| 49 × 49 | 0.333159 | 0.005526 | 0.036539 | 4.84% |
| 99 × 99 | 0.325098 | 0.002092 | 0.016959 | 2.31% |
| 199 × 199 | 0.320213 | 0.001075 | 0.008294 | 0.77% |

![Mean cooperation versus lattice size](../results/figures/mean_cooperation_vs_grid_size.png)

Across the investigated sizes, the mean cooperation estimate approached the theoretical reference. The absolute difference from the reference decreased by approximately **84.10%**, while the standard deviation of run-level means decreased by **80.54%** between the smallest and largest lattices. Error bars represent one sample standard deviation across seeds, not confidence intervals.

![Cooperation dynamics across lattice sizes](../results/figures/grid_size_cooperation_dynamics.png)

Temporal variability also decreased with size, as reflected by the average within-run standard deviations. This is distinct from reduced variability between independent run-level estimates.

### 5.2 Spatial organization and local activity

We compared four-color snapshots at generation 200 using seed 0, selected for reproducible illustration. The displayed states represent individual runs, not averages across seeds.

![Spatial patterns across lattice sizes](../results/figures/grid_size_spatial_comparison.png)

The mean switching fractions at generation 200 were 0.226989, 0.242567, and 0.239807 for the 49, 99, and 199 lattices, respectively. Local strategy activity therefore remained substantial (approximately 23–24%) despite the reduction in global cooperation variability. These are cross-seed averages at one generation, not long-term temporal averages of switching.

### 5.3 Finite-size effects

For a square lattice of side length $L$, the fraction of boundary cells is $(4L-4)/L^2$. It decreases from approximately 8% for the smallest lattice to 2% for the largest. This provides a possible explanation for the observed size dependence, because fixed-boundary agents have fewer interactions. However, our experiment does not isolate boundary effects from other finite-size effects, and three sizes are insufficient to establish an asymptotic scaling law.

## 6. Replication assessment

| Original observation | Evidence from our experiments | Assessment |
|---|---|---|
| Evolutionary kaleidoscope (Figure 3) | Four corresponding spatial configurations | Strong qualitative agreement |
| Preservation of symmetry | Reflection and rotation checks on all four snapshots | Confirmed in tested states |
| Boundary reached at generation 49 | No boundary defectors at 48; 276 at 49 | Exact agreement in propagation time |
| Kaleidoscope cooperation near 0.318 | Mean 0.316248 | Close numerical agreement (0.48% relative difference) |
| Relatively static cooperation between 0.70 and 0.95 | Mean 0.741598 | Within reported range |
| Chaotic cooperation near 0.318 | Mean 0.319866 | Close numerical agreement (0.66% relative difference) |
| More frequent changes in the chaotic regime | 8.81-fold increase in mean switching | Qualitatively consistent; additional quantitative metric |

## 7. Limitations

- Our deterministic tie-breaking convention is an explicit implementation choice; the paper does not specify how ties between strategies are resolved.
- Visual comparisons with the original figures are qualitative, and the original random initial lattice is unavailable.
- All statistics use finite lattices and observation windows. Agreement with the analytical approximation is not proof of exact equality or infinite-lattice convergence.
- The paired spatial-regime comparison uses one shared random initialization. The size experiment uses ten seeds per size, three lattice sizes, and one temptation value.
- Switching activity characterizes local strategy changes but is not a formal diagnostic of mathematical chaos.
- The size experiment does not separately identify the effects of boundaries, lattice size, and finite observation periods.

## 8. Conclusions

We independently implemented and validated the spatial Prisoner's Dilemma and reproduced the principal spatial phenomena investigated in Figures 1 and 3 of Nowak and May (1992). Our kaleidoscope experiment reproduced the characteristic symmetric patterns and boundary propagation at generation 49. Both chaotic-regime experiments yielded mean cooperation fractions close to the analytical reference, with relative differences below 1%. The paired spatial-regime experiment additionally quantified the substantial increase in local switching activity when the temptation parameter changed from 1.77 to 1.9.

Our lattice size experiment found that larger lattices yielded cooperation estimates closer to the reference and lower temporal and between-run variability under the tested conditions, while local activity remained substantial. Overall, we conclude that the investigated original phenomena were successfully replicated in qualitative terms and closely reproduced quantitatively, subject to the stated experimental limitations.

## Reference

Nowak, M. A., & May, R. M. (1992). *Evolutionary games and spatial chaos*. *Nature*, 359, 826–829. https://doi.org/10.1038/359826a0
