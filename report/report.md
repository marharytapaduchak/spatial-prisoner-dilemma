
# Spatial Prisoner's Dilemma
## Replication and Extended Analysis of Nowak & May (1992)

**System Analysis — Team Project**

**Authors:** Daryna Shevchuk, Marharyta Paduchak, Viktoriya Kibereva

## 1. Introduction and Research Objectives

This project independently implements and investigates the spatial evolutionary Prisoner's Dilemma introduced by Nowak and May (1992) in *Evolutionary Games and Spatial Chaos*.

The original study demonstrates that cooperation can persist through local spatial interactions without memory, conditional strategies, or recognition of opponents. Simple deterministic rules generate complex spatial patterns while maintaining relatively stable population-level cooperation.

Our objective is to reproduce the main findings of the original paper and extend the analysis by investigating factors that influence cooperation and spatial dynamics.

The project addresses the following research questions:

1. Can we independently implement and validate the original model?
2. Can we reproduce the evolutionary kaleidoscope and characteristic spatial regimes?
3. How does the temptation parameter $b$ affect cooperation and strategy switching?
4. How accurately can we reproduce the reported cooperation fraction of approximately 0.318?
5. How does lattice size affect cooperation and its variability?
6. How do initial cooperation density and spatial organization influence long-term outcomes?
7. How robust are the results across different random initial configurations?

## 2. Model and Methodology

### 2.1 Spatial Prisoner's Dilemma

The population occupies a two-dimensional square lattice. Each cell contains an agent following one of two strategies:

- **Cooperator ($C=1$):** always cooperates.
- **Defector ($D=0$):** always defects.

The simplified payoff matrix is:

| Player / Opponent | $C$ | $D$ |
|---|---:|---:|
| $C$ | 1 | 0 |
| $D$ | $b$ | 0 |

The parameter $b>1$ represents the temptation to defect.

The baseline model uses:

- A square lattice.
- Moore neighborhood with eight surrounding cells.
- Self-interaction.
- Fixed boundary conditions.
- Synchronous strategy updates.
- Deterministic imitation of the locally highest-scoring strategy.

If $k_i(t)$ is the number of cooperators in the interaction neighborhood of agent $i$, including itself, its total payoff is:

$$
P_i(t)=
\begin{cases}
k_i(t), & s_i(t)=C,\\
bk_i(t), & s_i(t)=D.
\end{cases}
$$

At each generation, every agent adopts the strategy of a highest-scoring player among its neighbors and itself.

All payoffs are calculated before updating the lattice. If both strategies achieve the same maximum local payoff, the agent retains its current strategy. This deterministic tie-breaking rule is our implementation choice, as the original paper does not explicitly specify how such ties are resolved.

### 2.2 Evaluation Metrics

**Cooperation fraction**

The proportion of cooperators at generation $t$:

$$
f_C(t)=\frac{1}{N}\sum_{i=1}^{N}s_i(t)
$$

where $N$ is the total number of cells.

**Post-transient mean cooperation**

$$
\bar f_C=
\frac{1}{T-t_0+1}
\sum_{t=t_0}^{T}f_C(t)
$$

Here, $t_0$ is the first generation included in the averaging window and $T$ is the final generation.

The transient period is excluded to reduce the influence of early population dynamics.

**Switching fraction**

The proportion of agents changing their strategy between consecutive generations:

$$
a(t)=\frac{1}{N}
\sum_{i=1}^{N}
\mathbf{1}[s_i(t)\ne s_i(t-1)]
$$

This metric measures local strategy activity, not mathematical chaos.

**Variability**

We distinguish between:

- Temporal standard deviation: fluctuations within an individual simulation.
- Standard deviation across seeds: variability between independent run-level estimates.

**C–C assortativity**

The fraction of neighboring pairs containing at least one cooperator in which both agents are cooperators:

$$
A_{CC}=\frac{E_{CC}}{E_{CC}+E_{CD}}
$$

For independent random placement at cooperation density $p$, the expected reference is:

$$
A_{CC}^{random}=
\frac{p^2}{1-(1-p)^2}
$$

Higher assortativity indicates stronger local cooperator clustering relative to the corresponding random-density baseline.

**Cooperator clusters**

Connected components of cooperating cells under eight-neighbor Moore connectivity.

**Reference cooperation**

The analytical approximation reported by Nowak and May is:

$$
f_C^*=12\ln(2)-8\approx0.317766
$$

Relative differences from this reference are calculated as:

$$
\text{Relative difference} =
\frac{\left|\bar{f}_{C}-f_{C}^{\ast}\right|}
{f_{C}^{\ast}}\times 100\%
$$

### 2.3 Implementation

The model was implemented in Python using NumPy and SciPy, with pandas for data analysis and Matplotlib for visualization.

The shared source code is organized as follows:

| Module | Purpose |
|---|---|
| `model.py` | Payoff calculation and strategy updates |
| `simulation.py` | Simulation execution and result storage |
| `visualization.py` | Spatial patterns and cooperation dynamics |
| `initial_conditions.py` | Random and clustered lattice generators |
| `experiments.py` | Multi-seed experiments and statistical analysis |
| `metrics.py` | Spatial clustering and assortativity metrics |

All experiments reuse the same core implementation, ensuring consistent interaction and update rules.

### 2.4 Model Validation

To validate the optimized implementation, we developed an independent reference implementation using explicit Python loops.

| Validation component | Result |
|---|---:|
| Core model tests | 67 passed |
| Simulation engine tests | 11 passed |
| Initial validation tests | **78/78 passed** |
| Reference comparison configurations | 48 |
| Generation-level comparisons | 240 |

The tests cover payoff calculations, neighborhood interactions, boundary conditions, synchronous updates, tie-breaking, deterministic behavior, generation indexing, statistics, and result storage.

These results validate the implementation under the specified model rules. Scientific replication is evaluated separately through the experiments below.

### 2.5 Visualization

The original four-color visualization convention is used throughout the spatial replication experiments:

| Color | Strategy transition |
|---|---|
| Blue | $C\rightarrow C$ |
| Red | $D\rightarrow D$ |
| Yellow | $C\rightarrow D$ |
| Green | $D\rightarrow C$ |

The colors represent strategy transitions rather than additional strategies.

### 2.6 Experimental Overview

| Experiment | Lattice | Generations | Averaging window | Seeds |
|---|---|---:|---|---:|
| Kaleidoscope | 99 × 99 | 2,000 | 300–2000 | Deterministic |
| Spatial regime replication | 200 × 200 | 300 | 100–300 | 1 |
| Lattice size sensitivity | 49, 99, 199 | 300 | 100–300 | 10 per size |
| Parameter sensitivity | 200 × 200 | 300 | 100–300 | 1 |
| Chaotic regime replication | 200 × 200 | 500 | 200–500 | 10 |
| Broad parameter scan | 99 × 99 | 250 | 120–250 | 3 per value |
| Refined parameter scan | 99 × 99 | 250 | 120–250 | 6 per value |
| Initial conditions and robustness | 100 × 100 | 300 | 50–300 | 20 per condition |

All averaging windows are inclusive.

## 3. Core Model and Spatial Replication

This section reproduces the main spatial phenomena presented in Figures 1 and 3 of the original paper and investigates lattice size sensitivity.

Corresponding notebooks:

- [`01_core_model.ipynb`](../notebooks/01_core_model.ipynb)
- [`02_spatial_replication.ipynb`](../notebooks/02_spatial_replication.ipynb)
- [`03_grid_size_sensitivity.ipynb`](../notebooks/03_grid_size_sensitivity.ipynb)

### 3.1 Evolutionary Kaleidoscope

We reproduced Figure 3 using a $99\times99$ lattice with one central defector and 9,800 cooperators.

The simulation uses:

- $b=1.9$.
- Fixed boundaries.
- Self-interaction.
- Deterministic initialization.

![Evolutionary kaleidoscope replication](../results/figures/figure_3_kaleidoscope_replication.png)

The reproduced configurations exhibit strong qualitative agreement with the original evolutionary kaleidoscope.

| Generation | Cooperators | Defectors | Cooperation | Switching fraction |
|---:|---:|---:|---:|---:|
| 30 | 7,364 | 2,437 | 0.751352 | 0.131007 |
| 217 | 3,920 | 5,881 | 0.399959 | 0.276298 |
| 219 | 3,528 | 6,273 | 0.359963 | 0.248546 |
| 221 | 3,440 | 6,361 | 0.350985 | 0.282012 |

Horizontal, vertical, and diagonal reflection symmetry, as well as rotational symmetry, were verified in all four examined configurations.

The defector pattern first reached the lattice boundary at generation 49, consistent with the original paper. At generation 48 there were no boundary defectors, while at generation 49 there were 276.

![Kaleidoscope boundary propagation](../results/figures/kaleidoscope_boundary_propagation.png)

### 3.2 Long-Term Kaleidoscope Dynamics

The kaleidoscope simulation was extended to 2,000 generations. Statistics were calculated over generations 300–2000.

| Metric | Result |
|---|---:|
| Mean cooperation | **0.316248** |
| Temporal standard deviation | 0.049472 |
| Reference approximation | 0.317766 |
| Absolute difference | 0.001518 |
| Relative difference | **0.48%** |

![Kaleidoscope cooperation dynamics](../results/figures/kaleidoscope_cooperation_history.png)

We also evaluated transient lengths of 100, 200, 300, 500, and 1,000 generations.

The resulting cooperation means ranged from 0.315079 to 0.319622, remaining close to the reference across all tested windows.

![Transient sensitivity](../results/figures/kaleidoscope_transient_sensitivity.png)

The results demonstrate close quantitative agreement. However, our finite-lattice temporal average is not identical to the expanding-region calculation used in Figure 2b of the original paper.

### 3.3 Replication of Spatial Dynamical Regimes

We reproduced the two spatial regimes shown in Figure 1 of Nowak and May.

Both simulations used the same $200\times200$ initial lattice with exactly 90% cooperators and 10% defectors, generated using seed 42.

The parameter values were:

- $b=1.77$: relatively static regime.
- $b=1.90$: chaotic regime.

![Replication of spatial dynamical regimes](../results/figures/figure_1_spatial_replication.png)

The relatively static regime contains cooperative regions separated by persistent defective structures. The chaotic regime exhibits more irregular patterns and frequent strategy changes.

| Metric | $b=1.77$ | $b=1.90$ |
|---|---:|---:|
| Cooperation at generation 200 | 0.742600 | 0.329675 |
| Final cooperation | 0.741975 | 0.321025 |
| Mean cooperation | **0.741598** | **0.319866** |
| Temporal SD | 0.000705 | 0.008590 |
| Mean switching fraction | 0.027184 | 0.239562 |

![Cooperation dynamics across spatial regimes](../results/figures/spatial_regime_cooperation_history.png)

![Quantitative comparison of spatial regimes](../results/figures/spatial_regime_quantitative_comparison.png)

The relatively static regime falls within the cooperation range of 0.70–0.95 reported in the original paper.

The chaotic-regime mean differs from the analytical reference by only **0.66%**, while the average switching fraction is approximately **8.81 times higher** than in the relatively static regime.

Changing only the temptation parameter therefore produces substantial differences in both global cooperation and local spatial activity.

### 3.4 Lattice Size Sensitivity

We investigated the effect of lattice size using three square lattices:

- 49 × 49.
- 99 × 99.
- 199 × 199.

For each size, ten random initial configurations with approximately 90% cooperators were generated using seeds 0–9.

All simulations used $b=1.9$, fixed boundaries, self-interaction, and 300 generations.

| Lattice size | Mean cooperation | SD across seeds | Mean temporal SD | Relative difference |
|---|---:|---:|---:|---:|
| 49 × 49 | 0.333159 | 0.005526 | 0.036539 | 4.84% |
| 99 × 99 | 0.325098 | 0.002092 | 0.016959 | 2.31% |
| 199 × 199 | 0.320213 | 0.001075 | 0.008294 | 0.77% |

![Mean cooperation versus lattice size](../results/figures/mean_cooperation_vs_grid_size.png)

![Cooperation dynamics across lattice sizes](../results/figures/grid_size_cooperation_dynamics.png)

Increasing lattice size produced:

- Cooperation estimates closer to the reference value.
- An 84.10% reduction in absolute difference from the reference.
- An 80.54% reduction in standard deviation across seeds.
- Lower temporal variability.

![Spatial patterns across lattice sizes](../results/figures/grid_size_spatial_comparison.png)

Despite lower global variability, local strategy switching remained substantial. The mean switching fractions at generation 200 were approximately 22.7%, 24.3%, and 24.0% for the three lattice sizes.

For a square lattice of side length $L$, the fraction of boundary cells is:

$$
\frac{4L-4}{L^2}
$$

This fraction decreases from approximately 8% for the smallest lattice to 2% for the largest.

Fixed boundaries may contribute to the observed size dependence because boundary agents have fewer interactions. However, the experiment does not isolate boundary effects from other finite-size effects.

## 4. Parameter Sensitivity and Quantitative Replication

This section investigates how the temptation parameter $b$ affects cooperation, evaluates the reproducibility of the chaotic regime, and examines transitions between different dynamical regimes.

Corresponding notebooks:

- [`04_parameter_sensitivity.ipynb`](../notebooks/04_parameter_sensitivity.ipynb)
- [`05_chaotic_regime.ipynb`](../notebooks/05_chaotic_regime.ipynb)
- [`06_critical_analysis.ipynb`](../notebooks/06_critical_analysis.ipynb)

### 4.1 Temptation Parameter Sensitivity

We performed a controlled parameter sweep over nine values of $b$.

Each simulation used:

- A $200\times200$ lattice.
- The same random initial configuration generated with seed 42.
- Initial cooperation fraction of 0.90025.
- 300 generations.
- Averaging window of generations 100–300.

Using the same initial configuration isolates the effect of changing $b$ within this experiment.

| Temptation $b$ | Mean cooperation | Final cooperation |
|---:|---:|---:|
| 1.10 | 0.981950 | 0.981950 |
| 1.30 | 0.856908 | 0.865175 |
| 1.50 | 0.822341 | 0.825600 |
| 1.70 | 0.713847 | 0.708350 |
| 1.77 | 0.740511 | 0.740000 |
| 1.85 | 0.320710 | 0.316275 |
| 1.90 | 0.320710 | 0.316275 |
| 1.95 | 0.320710 | 0.316275 |
| 2.10 | 0.036875 | 0.036875 |

![Cooperation trajectories for different temptation values](../results/figures/parameter_sensitivity_time_series.png)

![Mean and final cooperation versus temptation](../results/figures/parameter_sensitivity_mean_vs_b.png)

Cooperation generally decreases as defection becomes more rewarding. However, the relationship is not monotonic: mean cooperation at $b=1.77$ is higher than at $b=1.70$.

The largest decrease between adjacent sampled values occurs between $b=1.77$ and $b=1.85$, where cooperation drops by approximately 0.4198.

The identical outcomes at $b=1.85$, $1.90$, and $1.95$ are consistent with the deterministic model. Payoffs depend on integer neighbor counts, so changing $b$ does not necessarily change local payoff rankings within a parameter interval.

![Spatial configurations across temptation values](../results/figures/parameter_sensitivity_spatial_comparison.png)

The simulations reproduce three characteristic behaviors:

- Low $b$: cooperation dominates.
- Intermediate $b$: active coexistence of both strategies.
- High $b$: defection dominates.

At $b=1.90$, mean cooperation is 0.320710, approximately 0.93% above the analytical reference.

### 4.2 Chaotic-Regime Replication Across Random Seeds

To evaluate the robustness of the cooperation estimate, we performed ten independently initialized simulations at $b=1.90$.

| Parameter | Value |
|---|---|
| Lattice | 200 × 200 |
| Initial cooperation probability | 0.90 |
| Random seeds | 42–51 |
| Generations | 500 |
| Averaging window | 200–500 |

![Chaotic-regime cooperation trajectories](../results/figures/chaotic_regime_trajectories.png)

The results were:

| Statistic | Result |
|---|---:|
| Mean cooperation across seeds | **0.320533** |
| SD across seed-level means | **0.000511** |
| Reference approximation | 0.317766 |
| Absolute difference | 0.002767 |
| Relative difference | **0.87%** |
| Approximate 95% interval for the mean | [0.320216, 0.320850] |

![Cooperation variability across seeds](../results/figures/chaotic_regime_seed_variability.png)

The small standard deviation indicates that long-term cooperation estimates are consistent across the tested random initial configurations.

However, individual trajectories continue fluctuating over time. Stable population-level statistics therefore coexist with active local spatial dynamics.

The analytical reference falls outside the descriptive normal-approximation interval. Consequently, the result represents close numerical agreement rather than exact reproduction of the reference value. The interval is based on ten seeds and does not capture all sources of finite-size or model uncertainty.

We also compared the earlier and later halves of the post-transient window.

The average difference between the two windows was approximately +0.000391, suggesting limited sensitivity to this particular window division.

![Post-transient window comparison](../results/figures/chaotic_regime_window_comparison.png)

This comparison is descriptive and does not establish formal stationarity.

### 4.3 Critical Parameter Analysis

We performed a two-stage parameter scan to investigate the sharp changes observed in the initial sweep.

Both scans used:

- A $99\times99$ lattice.
- 250 generations.
- Averaging window of generations 120–250.
- Mean cooperation and switching fraction as evaluation metrics.

#### Broad Scan

The broad scan covered:

$$
b=1.70,\ 1.72,\ldots,\ 2.10
$$

Three random seeds were used for each of the 21 parameter values, resulting in 63 simulations.

![Broad parameter scan](../results/figures/critical_coarse_scan.png)

The largest adjacent change in mean cooperation was 0.434099, occurring between $b=1.800$ and $b=1.820$.

#### Refined Scan

The refined scan focused on the interval around the strongest observed transition:

$$
b=1.775,\ 1.780,\ldots,\ 1.845
$$

Six random seeds were used for each of the 15 parameter values, resulting in 90 simulations.

![Refined parameter scan](../results/figures/critical_refined_scan.png)

The strongest observed change occurred between $b=1.800$ and $b=1.805$.

| Metric | $b=1.800$ | $b=1.805$ |
|---|---:|---:|
| Mean cooperation | 0.751032 | 0.323591 |
| Mean switching fraction | 0.029540 | 0.237297 |
| SD across cooperation means | 0.009517 | 0.002966 |

Across this interval:

- Mean cooperation decreases by 0.427441.
- Switching fraction increases by 0.207757.
- Local strategy activity increases approximately eightfold.

![Comparison of broad and refined parameter scans](../results/figures/critical_transition_comparison.png)

These results identify a pronounced transition near $b=1.8$, consistent with the regime boundaries described in the original paper.

The interval $[1.800,1.805]$ represents the strongest sampled transition, rather than an independently established exact critical threshold.

### 4.4 Comparison Across Lattice Sizes

We additionally evaluated $b=1.90$ on the $99\times99$ lattice using six seeds.

| Lattice | Mean cooperation | SD across seeds | Relative difference |
|---|---:|---:|---:|
| 99 × 99 | 0.323591 | 0.002966 | 1.83% |
| 200 × 200 | 0.320533 | 0.000511 | 0.87% |

The larger lattice produces an estimate closer to the theoretical reference and lower variability across seeds.

This agrees with the lattice size sensitivity experiment. However, the simulation lengths and averaging windows also differ, so this comparison alone cannot isolate the effect of lattice size.

## 5. Initial Conditions, Spatial Structure and Seed Robustness

The original paper reports that chaotic-regime cooperation is approximately independent of most initial configurations.

We investigate how far this observation holds on a finite lattice, particularly when cooperators are initially scarce.

Corresponding notebook:

- [`07_initial_conditions_and_robustness.ipynb`](../notebooks/07_initial_conditions_and_robustness.ipynb)

### 5.1 Experimental Setup

| Parameter | Value |
|---|---|
| Lattice | 100 × 100 |
| Temptation | 1.9 |
| Boundary conditions | Fixed |
| Generations | 300 |
| Averaging window | 50–300 |
| Random seeds | 0–19 |

We investigated four aspects:

1. Initial cooperation fraction.
2. Random versus clustered initial configurations.
3. Robustness across random seeds.
4. Spatial clustering dynamics.

The main multi-seed experiments include 260 distinct condition–seed simulations. The random $p(C)=0.5$ condition is shared between the initial-density and layout-comparison experiments.

#### Regime Classification

Each simulation was assigned a final regime using the classifier implemented in `src/experiments.py`.

| Regime | Classification criterion |
|---|---|
| `all_defectors` | Final $f_C\leq10^{-4}$ |
| `all_cooperators` | Final $f_C\geq1-10^{-4}$ |
| `static_or_frozen` | Otherwise, post-transient temporal SD $\leq10^{-4}$ |
| `chaotic_coexistence` | All remaining runs |

The criteria are evaluated in the listed order.

These labels describe observed simulation behavior and are not formal mathematical diagnostics of chaos. The extinction and fixation thresholds also allow near-homogeneous final states.

### 5.2 Initial Grid Generators

We compared three types of spatial initialization:

- Uniform random placement.
- Gaussian-correlated clusters.
- Voronoi territories.

The Gaussian generator creates spatial patches using a smoothed random field. Its parameter $\sigma$ controls the clustering scale.

Random and Gaussian generators preserve the target number of cooperators, while Voronoi initialization matches the target density approximately.

![Initial spatial configurations](../results/figures/00_initial_layouts_preview.png)

| Layout (seed 42) | Cooperation | C–C assortativity | Number of C clusters | Mean cluster size |
|---|---:|---:|---:|---:|
| Random | 0.5000 | 0.332 | 47 | 106.4 |
| Gaussian, $\sigma=2$ | 0.5000 | 0.774 | 26 | 192.3 |
| Gaussian, $\sigma=5$ | 0.5000 | 0.905 | 5 | 1000.0 |
| Voronoi (20 seeds) | 0.4888 | 0.953 | 3 | 1629.3 |

Although the layouts have similar cooperation densities, their spatial organization differs substantially.

At $p(C)=0.5$, Moore connectivity can connect most randomly placed cooperators into one large component. Consequently, assortativity is more informative than the number of clusters alone.

### 5.3 Initial Cooperation Fraction and Seed Robustness

We evaluated five initial cooperation fractions:

$$
p(C)\in\{0.1,0.3,0.5,0.7,0.9\}
$$

Each condition was simulated using 20 random seeds.

| Initial $p(C)$ | Mean cooperation | SD across seeds | Chaotic | All D | All C | Static |
|---:|---:|---:|---:|---:|---:|---:|
| 0.1 | 0.113867 | 0.303573 | 5% | 85% | 10% | 0% |
| 0.3 | 0.338554 | 0.257853 | 70% | 10% | 10% | 10% |
| 0.5 | 0.363501 | 0.139112 | 95% | 0% | 5% | 0% |
| 0.7 | 0.324994 | 0.001520 | 100% | 0% | 0% | 0% |
| 0.9 | 0.325290 | 0.001065 | 100% | 0% | 0% | 0% |

![Cooperation dynamics and final regime frequencies](../results/figures/01_exp1_exp3_cooperation_and_regimes.png)

#### High Initial Cooperation

At $p(C)=0.7$ and $p(C)=0.9$, all 20 seeds reached chaotic coexistence.

Mean cooperation stabilized around 0.325, with very low variability across seeds.

These values are approximately 2.27% and 2.37% above the reference, respectively, similar to the results obtained for the $99\times99$ lattice.

#### Low and Intermediate Initial Cooperation

At $p(C)=0.1$, only one of 20 simulations reached chaotic coexistence, while 17 ended in defector dominance and two in cooperator dominance.

At $p(C)=0.3$, the population reached chaotic coexistence in 14 of 20 runs.

At $p(C)=0.5$, 19 runs reached chaotic coexistence, while one reached cooperator fixation.

These results demonstrate that initial density strongly influences whether a finite population reaches the chaotic regime.

#### Interpretation of Ensemble Means

Mean cooperation alone can be misleading when different simulations reach different regimes.

For example, at $p(C)=0.5$, one fixation run increases the ensemble mean from approximately 0.325 to 0.364.

At $p(C)=0.3$, the mean of 0.339 is relatively close to 0.318, despite 30% of runs ending outside the chaotic regime.

Regime frequencies must therefore be considered alongside means and standard deviations.

The frequencies are based on only 20 seeds per condition. Observing 20 successful runs out of 20 does not establish a true success probability of 100%; the lower bound of a 95% Wilson interval is approximately 84%.

### 5.4 Random Versus Clustered Initial Conditions

We compared random and clustered configurations at two initial cooperation densities: $p(C)=0.50$ and $p(C)=0.15$.

#### Initial Cooperation of 50%

| Layout | Initial assortativity | Mean cooperation | SD across seeds | Chaotic | Final mean cluster size |
|---|---:|---:|---:|---:|---:|
| Random | 0.333 | 0.363501 | 0.139112 | 95% | 523.2 |
| Gaussian, $\sigma=2$ | 0.769 | 0.324270 | 0.001648 | 100% | 24.8 |
| Gaussian, $\sigma=4$ | 0.877 | 0.324963 | 0.001383 | 100% | 26.1 |
| Gaussian, $\sigma=8$ | 0.938 | 0.324116 | 0.001600 | 100% | 24.8 |
| Voronoi | 0.939 | 0.324615 | 0.001591 | 100% | 24.8 |

Every clustered condition reached chaotic coexistence in all 20 runs.

Random initialization often produced a sharp early decline in cooperation, followed by recovery when cooperative groups survived.

Clustered configurations avoided this initial collapse and generally approached the long-term cooperation level more quickly.

The large average final cluster size in the random condition is influenced by one cooperator-fixation run containing a cluster of 10,000 cells.

#### Initial Cooperation of 15%

| Layout | Initial assortativity | Mean cooperation | SD across seeds | Chaotic | All D | All C | Static |
|---|---:|---:|---:|---:|---:|---:|---:|
| Random | 0.080 | 0.374431 | 0.422801 | 25% | 40% | 30% | 5% |
| Gaussian, $\sigma=2$ | 0.592 | 0.325599 | 0.001734 | 100% | 0% | 0% | 0% |
| Gaussian, $\sigma=4$ | 0.771 | 0.325014 | 0.001735 | 100% | 0% | 0% | 0% |
| Gaussian, $\sigma=8$ | 0.873 | 0.324388 | 0.001566 | 100% | 0% | 0% | 0% |

![Random versus clustered initial configurations](../results/figures/02_exp2_random_vs_clustered_errorbars.png)

At identical initial cooperation density, clustering increases the observed frequency of chaotic coexistence from 25% to 100%.

The standard deviation across seeds decreases from approximately 0.423 to 0.0016–0.0017, a reduction by a factor of about 250.

Across all tested clustered configurations, mean cooperation remains between 0.3241 and 0.3256, approximately 2.0–2.5% above the reference.

Differences between the tested Gaussian clustering scales are comparable to between-seed variability. We therefore do not establish a systematic effect of clustering scale on long-term cooperation.

### 5.5 Spatial Clustering Analysis

To investigate the mechanism behind cooperator persistence, we tracked C–C assortativity and mean cooperator cluster size over 150 generations.

Four individual simulations using seed 10 were examined:

- Random initialization, $p(C)=0.50$.
- Clustered initialization, $p(C)=0.50$, $\sigma=4$.
- Random initialization, $p(C)=0.15$.
- Clustered initialization, $p(C)=0.15$, $\sigma=4$.

![Spatial clustering dynamics](../results/figures/03_exp4_spatial_clustering.png)

#### Characteristic Spatial Structure

Configurations reaching chaotic coexistence exhibit similar spatial statistics:

| Metric | Approximate value |
|---|---:|
| Cooperation fraction | 0.325 |
| C–C assortativity | 0.52 |
| Mean cooperator cluster size | 20–30 cells |

Clustered configurations reach this characteristic structure within approximately 15–20 generations in the illustrated runs.

Random initialization may undergo an early collapse, followed by recovery and slower relaxation over approximately 80–100 generations.

The random configuration at $p(C)=0.15$ illustrated here loses all cooperators within approximately two generations.

#### Cooperation Through Spatial Clustering

At cooperation density $p=0.325$, the random-placement assortativity reference is:

$$
A_{CC}^{random}\approx0.19
$$

The observed assortativity of approximately 0.52 indicates that cooperators remain substantially more clustered than expected under random placement at the same density.

This is consistent with mutual cooperation inside clusters helping cooperators compete against neighboring defectors.

However, the experiments do not directly establish the causal mechanism or identify an exact assortativity threshold. In particular, the number of viable $2\times2$ cooperator blocks was not directly measured.

## 6. Overall Replication Assessment

The experimental results were compared with the main observations of Nowak and May (1992).

| Original observation | Our experimental result | Assessment |
|---|---|---|
| Evolutionary kaleidoscope | Corresponding symmetric spatial patterns at generations 30, 217, 219, and 221 | Strong qualitative agreement |
| Preservation of symmetry | Reflection and rotation symmetry verified | Confirmed |
| Boundary reached at generation 49 | First boundary defectors observed at generation 49 | Exact agreement |
| Relatively static regime with cooperation of 0.70–0.95 | Mean cooperation of 0.741598 at $b=1.77$ | Within reported range |
| Chaotic cooperation near 0.318 | Kaleidoscope mean of 0.316248 | 0.48% relative difference |
| Chaotic cooperation near 0.318 | Spatial regime mean of 0.319866 | 0.66% relative difference |
| Robust chaotic-regime cooperation | Mean of 0.320533 across ten seeds | 0.87% relative difference |
| Transition near $b=1.8$ | Strongest sampled transition between 1.800 and 1.805 | Strong agreement |
| Independence from initial conditions | Consistent outcomes at high initial cooperation and clustered layouts, but not at low random densities | Partially supported |

The results support the main scientific findings of the original paper while identifying limitations under specific finite-lattice conditions.

## 7. Discussion

### 7.1 Stable Global Cooperation and Active Local Dynamics

One of the most important findings is the coexistence of stable aggregate cooperation and continuously changing local spatial patterns.

In the chaotic regime, cooperation remains close to the reference approximation, even though approximately 24% of agents can change strategy between consecutive generations.

A stable population-level statistic therefore does not imply a static spatial system.

This illustrates how complex emergent behavior can arise from simple deterministic local interactions.

### 7.2 Influence of the Temptation Parameter

The parameter $b$ strongly influences both cooperation and strategy-switching activity.

The sharp transition near $b=1.8$ demonstrates that a small parameter change can produce a substantial change in population-level behavior.

The refined scan extends the original replication by quantifying this transition in terms of both cooperation and switching fraction.

The results are also consistent with the discrete nature of local payoff rankings, which explains why some parameter intervals produce identical trajectories.

### 7.3 Finite-Size Effects

Increasing lattice size reduces the difference between simulated cooperation and the analytical reference.

Larger lattices also exhibit lower temporal variability and more consistent cooperation estimates across random seeds.

The results suggest that finite-size effects contribute to the small systematic differences between our simulations and the original approximation.

However, fixed-boundary effects and other finite-size effects were not independently isolated.

### 7.4 Robustness of the Chaotic Regime

The initial-condition experiments reveal an important distinction between:

- The characteristic cooperation level once chaotic coexistence is reached.
- The probability of reaching chaotic coexistence from a given initial configuration.

The first is relatively robust: simulations reaching chaotic coexistence generally stabilize around 0.32–0.33.

The second depends strongly on initial density and spatial organization, especially when cooperators are scarce.

At an initial cooperation density of 15%, clustered configurations reached chaotic coexistence in every tested run, while random configurations did so in only 25% of runs.

Thus, spatial structure influences not only the dynamics of cooperation but also whether the population reaches the chaotic regime at all.

This qualifies the original observation concerning independence from initial conditions. Since the original study considered larger lattices and asymptotic behavior, the finite-lattice results do not necessarily contradict its conclusions.

## 8. Limitations

The following limitations should be considered when interpreting our results:

- The deterministic tie-breaking convention is an implementation choice and may affect outcomes at parameter values with equal local payoffs.
- The original random initial lattices are unavailable, so spatial comparisons are qualitative rather than pixel-identical.
- All experiments use finite lattices and finite simulation horizons. Agreement with the analytical approximation does not establish infinite-lattice convergence.
- The initial parameter sweep and paired spatial-regime replication use a single random configuration.
- Different experiments use different lattice sizes, initialization procedures, simulation lengths, and averaging windows.
- Fixed-boundary effects were not isolated from other finite-size effects.
- The critical parameter scan identifies the strongest sampled transition, not an independently proven exact critical threshold.
- Switching fraction and regime classification are operational measures rather than formal diagnostics of mathematical chaos.
- Initial-condition experiments use one lattice size and one temptation value.
- Between-seed estimates are based on relatively small samples of 3–20 runs per condition.
- The 50-generation transient may be insufficient for some low-density random configurations.
- Ensemble means may conceal extinction, fixation, or frozen outcomes.
- Voronoi initialization only approximately matches the target cooperation density.
- The spatial clustering trajectories are individual illustrative runs, and the proposed survival mechanism was not directly tested causally.

These limitations do not invalidate the observed agreement but restrict stronger claims about exact replication, universality, and asymptotic behavior.

## 9. Conclusions

We independently implemented and validated the spatial Prisoner's Dilemma model introduced by Nowak and May (1992).

The main original findings were successfully reproduced:

- The characteristic evolutionary kaleidoscope and preservation of spatial symmetry.
- Boundary propagation at generation 49.
- Distinct relatively static and chaotic spatial regimes.
- Chaotic-regime cooperation close to the analytical approximation of 0.318.
- A pronounced dynamical transition near $b=1.8$.

Our numerical estimates show close agreement with the original reference:

| Experiment | Mean cooperation | Relative difference |
|---|---:|---:|
| Evolutionary kaleidoscope | 0.316248 | 0.48% |
| Spatial regime replication | 0.319866 | 0.66% |
| Chaotic regime across ten seeds | 0.320533 | 0.87% |
| Lattice size sensitivity (199 × 199) | 0.320213 | 0.77% |

The additional experiments extended the original study by demonstrating that:

- Larger lattices produce more stable cooperation estimates closer to the reference approximation.
- The transition near $b=1.8$ is accompanied by an approximately eightfold increase in local switching activity.
- Long-term cooperation estimates are highly consistent across seeds when the chaotic regime is reached.
- Initial spatial clustering substantially increases the observed probability of chaotic coexistence when cooperators are scarce.
- Stable aggregate cooperation does not imply static local behavior.

**Did we reproduce the original results?**

Yes. Our experiments achieved successful qualitative replication of the main spatial phenomena and close quantitative replication of the reported cooperation level.

The numerical results are not exactly identical to the analytical reference, and initial-condition independence holds only partially under the tested finite-lattice conditions.

Overall, the project supports the central conclusion of Nowak and May: spatial organization alone can sustain cooperation and generate complex population-level behavior through simple deterministic local interactions.

## 10. Reproducibility

All experiments use shared Python modules, documented parameters, and recorded random seeds.

The repository contains:

- Seven experimental Jupyter notebooks.
- Reusable model and simulation modules.
- Automated tests.
- Numerical results in `results/data/`.
- Generated figures in `results/figures/`.
- A separate review of the original paper in [`paper_review.md`](../paper_review.md).

Detailed experiment-specific reports are available in:

- [`part_1_results.md`](part_1_results.md)
- [`part_2_results.md`](part_2_results.md)
- [`part_3_results.md`](part_3_results.md)

To reproduce the experiments, install the dependencies specified in `requirements.txt` and execute the relevant notebooks.

## 11. Team Contributions

| Team member | Main contributions |
|---|---|
| Daryna Shevchuk | Core model implementation, validation, automated testing, kaleidoscope replication, spatial regimes, lattice size sensitivity |
| Marharyta Paduchak | Parameter sensitivity, quantitative chaotic-regime replication, multi-seed analysis, critical parameter scans, switching activity |
| Viktoriya Kibereva | Initial condition generators, initial density analysis, spatial clustering, regime classification, seed robustness |

All experiments were conducted using the shared core model.

## Reference

Nowak, M. A., & May, R. M. (1992). Evolutionary games and spatial chaos. *Nature*, 359, 826–829. https://doi.org/10.1038/359826a0
