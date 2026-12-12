# Parameter sensitivity, chaotic regime replication, and critical analysis

## 1. Research objectives and experimental setup

We investigated how the temptation to defect, denoted by $b$, affects cooperation and spatial strategy dynamics in the Nowak–May (1992) spatial Prisoner's Dilemma. The work had three objectives: (1) characterize cooperation across a range of temptation values, (2) assess whether the reported chaotic-regime cooperation level can be reproduced across independent initial configurations, and (3) identify and examine regions of pronounced changes in cooperation and strategy-switching activity.

All experiments used the shared implementation in `src/model.py` and `src/simulation.py`, with a two-dimensional square lattice, cooperative and defective strategies ($C=1$, $D=0$), Moore neighborhoods, self-interaction, fixed boundary conditions, and synchronous deterministic updating. The payoff parameters were $R=1$, $T=b$, and $S=P=0$. For every experiment, time-averaged cooperation was computed only after an explicitly defined transient period. Random initial configurations were generated using recorded seeds. The baseline initial probability of cooperation was $0.90$.

The experiments are documented in `notebooks/04_parameter_sensitivity.ipynb`, `notebooks/05_chaotic_regime.ipynb`, and `notebooks/06_critical_analysis.ipynb`. Figures and CSV data are stored under `results/figures/` and `results/data/`.

## 2. Temptation parameter sensitivity

We first performed a controlled sweep over nine temptation values, $b \in \{1.10,1.30,1.50,1.70,1.77,1.85,1.90,1.95,2.10\}$. Each simulation used a $200\times200$ lattice, the same random initial configuration (seed 42, initial cooperation $0.90025$), and 300 generations. We averaged the fraction of cooperators over generations 100–300, inclusive. Using the same starting lattice isolates the effect of changing $b$ within this experiment.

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

![Cooperation trajectories for selected temptation values](../results/figures/parameter_sensitivity_time_series.png)

![Mean and final cooperation as functions of temptation](../results/figures/parameter_sensitivity_mean_vs_b.png)

The overall tendency was for cooperation to decline as defection became more rewarding, but the dependence was not monotonic over the sampled values. For instance, the mean cooperation fraction was higher at $b=1.77$ (0.740511) than at $b=1.70$ (0.713847). The largest change between adjacent *sampled* values was between $b=1.77$ and $b=1.85$, where mean cooperation decreased by approximately 0.4198. This was evidence of a potentially sharp transition, not an estimate of its exact location: the tested values were too widely spaced to locate it more precisely.

Spatial configurations at generation 300 provide a complementary qualitative view of these regimes. At lower values of $b$, cooperation remained prevalent; in the intermediate range, cooperative and defective regions coexisted; at $b=2.10$, the final population was overwhelmingly defective.

![Spatial configurations for different temptation values](../results/figures/parameter_sensitivity_spatial_comparison.png)

At $b=1.90$, the mean cooperation fraction was 0.320710, an absolute difference of 0.002944 (approximately 0.93%) from the reference approximation 0.317766 used for the corresponding chaotic regime. Since this initial survey used only one random configuration per parameter, it did not quantify between-seed uncertainty; that was addressed separately.

## 3. Chaotic-regime replication and reproducibility

To assess the stability of the cooperation estimate, we simulated ten independently seeded random initial configurations (seeds 42–51) at $b=1.90$. Each run used a $200\times200$ lattice with approximately 90% cooperators and lasted 500 generations. The reported mean for each run was calculated over generations 200–500, inclusive. We then summarized those ten run-level means.

| Statistic | Result |
|---|---:|
| Temptation parameter | 1.90 |
| Lattice size | 200 × 200 |
| Independent initial seeds | 10 |
| Generations per run | 500 |
| Averaging window | 200–500 |
| Mean cooperation across seeds | **0.320533** |
| Standard deviation across seed means | **0.000511** |
| Reference approximation | 0.317766 |
| Absolute difference | 0.002767 |
| Relative difference | 0.87% |
| Descriptive normal-approximation 95% interval for the mean | [0.320216, 0.320850] |

![Cooperation trajectories across ten initial configurations](../results/figures/chaotic_regime_trajectories.png)

![Variability of mean cooperation across seeds](../results/figures/chaotic_regime_seed_variability.png)

The observed mean closely approximated the reference value in relative terms. The standard deviation between run-level averages was small, even though individual trajectories continued fluctuating over time. Thus, similar population-level averages did not imply that individual lattice states were static. However, the benchmark value fell outside the descriptive interval reported above. We therefore characterize the outcome as **close numerical agreement**, not an exact reproduction or proof that the simulated and reference means are identical. The interval uses a normal approximation with only ten seeds and does not account for all sources of model or finite-size uncertainty.

We also compared the earlier and later halves of the post-transient observations. The mean difference (later minus earlier) across the ten runs was approximately +0.000391. The magnitude was small relative to the overall cooperation level, suggesting limited sensitivity to this particular division of the observation window. This descriptive comparison is not a formal stationarity test.

![Comparison of earlier and later post-transient windows](../results/figures/chaotic_regime_window_comparison.png)

## 4. Critical parameter and switching-activity analysis

To investigate abrupt changes more systematically, we ran a two-stage parameter scan. Unlike the preceding experiments, this stage used a $99\times99$ lattice and 250 generations per run; averages were calculated over generations 120–250, inclusive. These smaller lattices made repeated parameter scans computationally practical. In addition to mean cooperation, we measured the **switching fraction**, the proportion of cells changing strategy between consecutive generations. This statistic quantifies local dynamical activity but is not, by itself, a mathematical test for chaos.

### 4.1 Broad scan

The initial scan covered $b=1.70$ through $b=2.10$ in increments of 0.02, with three initial seeds for each value (63 simulations). For the largest adjacent difference in mean cooperation, the scan identified the interval $b=1.800$–$1.820$, with a change of **0.434099**.

![Broad scan of cooperation and switching activity](../results/figures/critical_coarse_scan.png)

### 4.2 Refined scan

A second scan centered on the most pronounced change, covering $b=1.775$–$1.845$ in increments of 0.005 with six random seeds per value (90 simulations). Its largest observed adjacent change occurred between **$b=1.800$ and $b=1.805$**.

| Measure | $b=1.800$ | $b=1.805$ |
|---|---:|---:|
| Mean cooperation | 0.751032 | 0.323591 |
| Mean switching fraction | 0.029540 | 0.237297 |
| Standard deviation of run-level cooperation means | 0.009517 | 0.002966 |

The adjacent decrease in cooperation was **0.427441**, accompanied by an increase in switching activity of approximately **0.207757** (roughly eightfold). This joint change indicates a transition from a more cooperative, less frequently changing spatial regime to a regime with much more local strategy activity under the tested conditions.

![Refined scan of cooperation and switching activity](../results/figures/critical_refined_scan.png)

![Broad and refined scans with candidate transition interval](../results/figures/critical_transition_comparison.png)

The sharpest *sampled* transition was therefore bracketed by 1.800 and 1.805. It is an empirical interval dependent on the model implementation, lattice size, observation window, initial configurations, and sampling step—not a universally established critical parameter. Other transitions were also visible in the broad scan; this refined study was intentionally focused on the largest one.

### 4.3 Comparison with the cooperation reference

We separately evaluated $b=1.90$ using six seeds on the $99\times99$ lattice. The mean cooperation was **0.323591**, with a between-seed standard deviation of **0.002966**. Compared with 0.317766, the absolute difference was **0.005825** (1.83%). This was somewhat less accurate than the $200\times200$ replication (0.87% relative difference), consistent with the possibility of finite-size and sampling effects; this comparison alone does not isolate their causes because the simulation lengths and averaging windows also differed.

## 5. Replication assessment

| Aspect | Evidence from our experiments | Assessment |
|---|---|---|
| Dependence of cooperation on temptation $b$ | Strong changes in mean cooperation across the parameter sweep | Qualitative agreement with the model's expected parameter sensitivity |
| Cooperation near 0.318 in the investigated $b=1.90$ regime | 0.320533 across ten seeds on a $200\times200$ lattice | Close quantitative agreement (0.87% relative difference) |
| Distinct spatial regimes | Cooperation and switching fraction change sharply across selected values of $b$ | Supported by the simulations |
| Reproducibility across initial random configurations | Across-seed SD of 0.000511 for the ten-run $b=1.90$ study | Stable run-level averages under the tested conditions |
| Detailed location of a pronounced transition | Strongest sampled transition bracketed by $b=1.800$–$1.805$ | New numerical analysis; not an exact theoretical critical point |

Our analysis extends the replication by moving beyond one simulation trajectory. The independent-seed study quantified the consistency of the chaotic-regime cooperation estimate, and the two-stage parameter scan related changes in global cooperation to local strategy switching.

## 6. Limitations

The analysis is subject to several limitations:

- The first parameter sweep uses a single initial random configuration per value of $b$, so that experiment alone cannot characterize between-seed variability.
- The repeated-run experiments use finite lattices, specific initialization probabilities, fixed boundaries, and finite simulation horizons. Their averages need not exactly match an infinite-system approximation.
- Different experiments use different lattice sizes and averaging windows, so numerical comparisons across experiments should not be interpreted as isolating any one cause of a difference.
- The deterministic strategy-update rule includes an explicit tie-breaking choice, which may affect configurations with equal maximum payoffs.
- The term *chaotic regime* follows the spatial behavior described in the original study. We quantify fluctuations and switching but do not calculate a formal chaos diagnostic.
- The refined scan locates the strongest change on its parameter grid, not a uniquely proven critical threshold, and does not establish that other transitions are absent.

## 7. Conclusions

The independently implemented spatial Prisoner's Dilemma showed pronounced sensitivity to the temptation to defect. Over the initial parameter sweep, cooperation generally decreased as $b$ increased, with non-monotonic variation and sharp changes between some values. The repeated simulations at $b=1.90$ produced a long-run cooperation estimate of **0.320533 ± 0.000511** (mean ± standard deviation across ten seed-level means), close to the reference approximation 0.317766. Individual populations continued to change despite the small variability between long-run averages.

The high-resolution parameter analysis identified its largest observed transition between **$b=1.800$ and $b=1.805$**: average cooperation fell from 0.751032 to 0.323591, while the average switching fraction rose from 0.029540 to 0.237297. This adds evidence that an apparently stable aggregate measure and active local dynamics are distinct aspects of the model's behavior.

Overall, these experiments support **successful qualitative replication and close, but not exact, quantitative replication** of the investigated cooperation behavior. The additional sensitivity and reproducibility analyses clarify where outcomes are robust within the tested configurations and where finite-size effects, experimental choices, and transition resolution limit stronger claims.

## Reference

Nowak, M. A., & May, R. M. (1992). *Evolutionary games and spatial chaos*. *Nature*, 359, 826–829. https://doi.org/10.1038/359826a0
