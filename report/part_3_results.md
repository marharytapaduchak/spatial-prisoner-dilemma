# Initial conditions, spatial structure, and seed robustness

## 1. Research objectives and experimental setup

Nowak and May (1992) report that, for $1.8<b<2$, the asymptotic cooperator fraction of the spatial Prisoner's Dilemma fluctuates around $f_C\approx0.318$ "for almost all starting proportions and configurations", and that the long-term outcome is largely independent of the initial conditions. We tested how far this claim holds on a finite lattice, and whether it depends on (i) the initial cooperator density, (ii) the initial *spatial arrangement* of cooperators at a fixed density, and (iii) the random seed. We also measured local spatial structure to identify a mechanism behind the results. The experiments are documented in `notebooks/07_initial_conditions_and_robustness.ipynb`. Numerical outputs are stored under `results/data/` and figures under `results/figures/`.

All experiments use the shared core model (`src/model.py`) validated in the first part of the project: binary strategies ($C=1$, $D=0$), payoffs $R=1$, $T=b$, $S=P=0$, a Moore neighbourhood with self-interaction, fixed boundaries, synchronous updating and imitation of the highest-scoring neighbour. We fixed $b=1.9$ throughout, which lies in the chaotic interval of the original paper. The theoretical reference is $f_C^*=12\ln 2-8\approx0.317766$. Relative differences from this reference are defined as $|\bar f_C-f_C^*|/f_C^*$.

| Parameter | Value |
|---|---|
| Lattice | $100\times100$, fixed boundaries |
| Temptation | $b=1.9$ |
| Generations | 300 |
| Transient discarded | first 50 generations |
| Seeds | 0–19 (20 per condition) |

The four experiments were:

1. **Initial cooperation fraction.** $p(C)\in\{0.1,0.3,0.5,0.7,0.9\}$ on uniformly random lattices.
2. **Random versus clustered initial conditions.** At fixed $p(C)=0.5$ and at a scarcity level $p(C)=0.15$, uniformly random lattices were compared with spatially clustered ones.
3. **Robustness across seeds.** Between-seed mean and standard deviation, and the frequency of each final dynamical regime, were computed from the 20 seeds of each condition (this analysis shares its data with Experiment 1).
4. **Spatial clustering analysis.** Neighbour assortativity and cooperator cluster sizes were tracked over time and related to the long-term outcome.

In total we ran 260 distinct condition–seed simulations. The random $p(C)=0.5$ condition appears in both Experiments 1 and 2. Because seeds are fixed, the two runs of this condition gave identical statistics, which also confirms that the pipeline is deterministic given the seed.

**Post-transient statistics.** For each run, the post-transient mean is the mean cooperation fraction after the first 50 generations (generations 50–300). "SD across seeds" is the standard deviation of the 20 run-level quantities.

**Regime classification.** Every run was assigned a final regime: `chaotic_coexistence`, `all_defectors`, `all_cooperators` or `static_or_frozen`. [TO CONFIRM: state the criteria used by the classifier, e.g. thresholds on the final cooperation fraction and on the post-transient switching or variance.] These labels are operational descriptions of the final state, not a formal diagnostic of mathematical chaos.

**Spatial metrics.** We define the *C–C assortativity* as the fraction of neighbouring cell pairs containing at least one cooperator in which both cells are cooperators. For a lattice with no spatial correlation this equals $p^2/\left(1-(1-p)^2\right)$, which gives 0.333 at $p=0.5$ and 0.081 at $p=0.15$. These values match the measured values for the random grids (0.333 and 0.080), which supports this reading of the metric. Cooperator clusters are connected components of cooperator cells under 8-neighbour (Moore) connectivity.

## 2. Initial grid generators

We compared four layouts at $p(C)=0.5$: uniformly random placement, Gaussian-correlated clustered grids (correlation scale $\sigma=2.0$ and $5.0$ shown in the preview; $\sigma\in\{2,4,8\}$ in the experiments), and Voronoi territories with 20 seeds.

![Initial spatial configurations at p(C) = 0.5](../results/figures/00_initial_layouts_preview.png)

| Layout (seed 42) | Cooperation fraction | C–C assortativity | Cooperator clusters | Mean cluster size |
|---|---:|---:|---:|---:|
| Uniform random | 0.5000 | 0.332 | 47 | 106.4 |
| Gaussian clustered ($\sigma=2$) | 0.5000 | 0.774 | 26 | 192.3 |
| Gaussian clustered ($\sigma=5$) | 0.5000 | 0.905 | 5 | 1000.0 |
| Voronoi (20 seeds) | 0.4888 | 0.953 | 3 | 1629.3 |

The generators match the global density exactly for the random and Gaussian layouts but differ sharply in spatial correlation. The Voronoi generator matches the target density only approximately (0.4888 in this example). Voronoi results are therefore matched in density only to within a few percentage points. Note that the 8-neighbour connectivity merges random cooperators into one very large cluster at $p=0.5$ (the largest cluster contains 97% of cooperators), so the number of clusters is not a good measure of clustering at this density. Assortativity separates the layouts better.

## 3. Initial cooperation fraction and seed robustness (Experiments 1 and 3)

We ran 20 seeds for each $p(C)\in\{0.1,0.3,0.5,0.7,0.9\}$.

| Initial $p(C)$ | Post-transient mean $f_C$ | SD across seeds | Final $f_C$ (mean ± SD) | Chaotic | All D | All C | Static/frozen |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.1 | 0.113867 | 0.303573 | 0.114725 ± 0.309796 | 5% | 85% | 10% | 0% |
| 0.3 | 0.338554 | 0.257853 | 0.333075 ± 0.265339 | 70% | 10% | 10% | 10% |
| 0.5 | 0.363501 | 0.139112 | 0.356025 ± 0.152772 | 95% | 0% | 5% | 0% |
| 0.7 | 0.324994 | 0.001520 | 0.331450 ± 0.015449 | 100% | 0% | 0% | 0% |
| 0.9 | 0.325290 | 0.001065 | 0.327225 ± 0.012201 | 100% | 0% | 0% | 0% |

![Cooperation trajectories and final regime frequencies](../results/figures/01_exp1_exp3_cooperation_and_regimes.png)

**High densities.** At $p(C)=0.7$ and $0.9$, all 20 seeds reached chaotic coexistence, and the between-seed SD of the post-transient mean was about $10^{-3}$. The means (0.3250 and 0.3253) lie 2.27% and 2.37% above the reference. The offset is the same sign and size as the finite-lattice excess found for the 99×99 lattice in the lattice-size experiment (0.3251, 2.31%). Starting from 90% cooperators, the ensemble mean drops from 0.90 to about 0.20 within roughly five generations, overshoots to about 0.37 near generation 10, and settles near 0.32 by about generation 20.

**Low and intermediate densities.** Below $p(C)=0.7$, the outcome of a single run depends strongly on the seed. At $p(C)=0.1$, 17 of 20 runs ended with all defectors, 2 with all cooperators and only 1 in chaotic coexistence. At $p(C)=0.3$, 14 runs were chaotic and the other six were split equally between extinction, fixation and frozen configurations. At $p(C)=0.5$, 19 runs were chaotic and one run ended with all cooperators. In the trajectories, the ensemble mean for random lattices with $p(C)\le0.7$ collapses to nearly zero within the first few generations, then recovers only in runs where cooperator nuclei survive.

**Ensemble means can mislead.** The post-transient means at $p(C)=0.3$ (0.3386) and $p(C)=0.5$ (0.3635) are close to the reference, but this is partly coincidental: 30% and 5% of the runs, respectively, are not chaotic. A single fixation run ($f_C=1$) among 20 raises the mean at $p(C)=0.5$ from about 0.325 to about 0.36 and inflates the SD to 0.139. At $p(C)=0.1$, the mean of 0.114 and SD of 0.304 describe a bimodal distribution in which almost no run is near the mean. For $p(C)\le0.5$ the between-seed SD is roughly 90–300 times larger than for $p(C)\ge0.7$. We therefore report regime frequencies alongside means and SDs.

**Uncertainty of the frequencies.** With 20 seeds, regime frequencies are coarse. For example, observing 20 of 20 chaotic runs is consistent with a true probability as low as roughly 84% (lower end of a 95% Wilson interval, our calculation), and the 5% outcomes at $p=0.1$ and $p=0.5$ are single runs. These frequencies should be read as indicative rather than precise.

## 4. Random versus clustered initial conditions (Experiment 2)

At fixed $p(C)$, we compared uniformly random lattices with Gaussian-clustered lattices ($\sigma=2,4,8$) and, at $p(C)=0.5$, Voronoi territories, using the same 20 seeds.

**Table 4.1 — $p(C)=0.50$.**

| Initial layout | Initial assortativity | Post-transient mean $f_C$ | SD across seeds | Final assortativity | Chaotic | Final mean cluster size |
|---|---:|---:|---:|---:|---:|---:|
| Random | 0.333 | 0.363501 | 0.139112 | 0.543 | 95% | 523.2 |
| Gaussian $\sigma=2$ | 0.769 | 0.324270 | 0.001648 | 0.522 | 100% | 24.8 |
| Gaussian $\sigma=4$ | 0.877 | 0.324963 | 0.001383 | 0.527 | 100% | 26.1 |
| Gaussian $\sigma=8$ | 0.938 | 0.324116 | 0.001600 | 0.518 | 100% | 24.8 |
| Voronoi (20 seeds) | 0.939 | 0.324615 | 0.001591 | 0.523 | 100% | 24.8 |

**Table 4.2 — scarcity test, $p(C)=0.15$.**

| Initial layout | Initial assortativity | Post-transient mean $f_C$ | SD across seeds | Chaotic | All D |
|---|---:|---:|---:|---:|---:|
| Random | 0.080 | 0.374431 | 0.422801 | 25% | 40% |
| Gaussian $\sigma=2$ | 0.592 | 0.325599 | 0.001734 | 100% | 0% |
| Gaussian $\sigma=4$ | 0.771 | 0.325014 | 0.001735 | 100% | 0% |
| Gaussian $\sigma=8$ | 0.873 | 0.324388 | 0.001566 | 100% | 0% |

For the random lattice at $p(C)=0.15$, the remaining 35% of runs ended in neither chaotic coexistence nor extinction. [TO CONFIRM: report the exact split between `all_cooperators` and `static_or_frozen` from `exp2_summary_p15.csv`.]

![Random versus clustered initial conditions](../results/figures/02_exp2_random_vs_clustered_errorbars.png)

*In the right-hand panel the error bar of the random condition (mean ± SD = 0.374 ± 0.423) extends beyond the plotted axis range.*

**Early dynamics at $p(C)=0.5$.** Random lattices lose almost all cooperators within the first three to five generations (the ensemble mean falls to about 0.01) and take roughly 40–50 generations to recover. The Gaussian-clustered lattices do not collapse: cooperation first rises to about 0.53–0.56, then relaxes towards the attractor within about 20 generations, with a temporary dip below the attractor (to about 0.27 for $\sigma=2$). The Voronoi lattices start slightly below 0.5 and move to the attractor without a pronounced surge.

**Outcome.** Every clustered configuration, at both densities, reached chaotic coexistence in all 20 seeds, with post-transient means between 0.3241 and 0.3256 (2.0–2.5% above the reference) and an SD across seeds of at most 0.0017. The differences between the clustered conditions are of the same order as the seed-to-seed SD, so we do not attribute any systematic effect to the clustering scale within the range tested.

**Scarcity.** Placing the same 15% of cooperators in clusters, rather than at random, raised the fraction of runs reaching chaotic coexistence from 25% to 100% and reduced the between-seed SD from 0.423 to 0.0016–0.0017, a factor of about 250. At identical global density, the initial spatial arrangement therefore decided whether the cooperators survived.

## 5. Spatial clustering analysis (Experiment 4)

To investigate the mechanism, we followed the C–C assortativity and the mean cooperator cluster size over 150 generations in four single runs (seed 10): random and clustered ($\sigma=4$) lattices at $p(C)=0.5$ and $p(C)=0.15$. We also related the initial assortativity of every Experiment 2 run to its post-transient cooperation.

![Spatial clustering dynamics](../results/figures/03_exp4_spatial_clustering.png)

**Convergence to a common spatial structure.** The surviving runs approach the same configuration regardless of their initial layout: assortativity of about 0.52 and a mean cooperator cluster of 20–30 cells (final ensemble averages of 24.8–26.1 cells in Table 4.1). Clustered lattices reach this state within roughly 15–20 generations. The random $p(C)=0.5$ run first loses its cooperators, then overshoots (assortativity peaking at about 0.81 and mean cluster size at about $2\times10^2$ cells around generation 10), and relaxes to the common structure only after about 80–100 generations.

**Cooperators persist in clusters.** In the chaotic state cooperators make up about 32.5% of cells but are strongly clustered. Assortativity of 0.52 compares with about 0.19 expected if the same cooperator density were placed at random (our calculation from the formula in Section 1). This is consistent with cooperators surviving in groups where mutual cooperation ($R=1$) offsets the higher payoff $T=1.9$ of neighbouring defectors, as proposed by Nowak and May.

**Initial assortativity and survival.** Random lattices at $p(C)=0.15$ have an initial assortativity of about 0.08 and often go extinct (the single random $p(C)=0.15$ run traced here lost all cooperators within about two generations; its curves are flat at the plotting floor). Clustered lattices starting above about 0.59 all survived. The scatter of initial assortativity against long-term cooperation shows only chaotic outcomes ($f_C\approx0.32$) and extinction ($f_C=0$) within the plotted range. Fixation runs ($f_C=1$) lie above the plotted axis limit and are not visible. Our data do not locate a sharp threshold: the random $p(C)=0.5$ lattices (initial assortativity 0.33) had 95% chaotic runs, and no condition was tested between 0.33 and 0.59 at equal density.

## 6. Comparison with the original paper

| Original observation | Evidence from our experiments | Assessment |
|---|---|---|
| $f_C\approx0.318$ for almost all starting proportions (Fig. 2) | Post-transient mean 0.3250–0.3253 for $p(C)\ge0.7$ and 0.3241–0.3256 for all clustered lattices (20/20 chaotic in each) | Close agreement; consistently 2.0–2.5% above the reference, similar to our finite-lattice excess at 99×99 |
| Outcome independent of initial conditions | Holds at $p(C)\ge0.7$ and for all clustered lattices; fails in 5–95% of runs for random lattices at $p(C)\le0.5$ on 100×100 | Partly supported on this finite lattice; larger lattices not tested |
| Fig. 1b: chaotic regime from 10% defectors | $p(C)=0.9$: 20/20 chaotic, SD 0.0011 | Consistent |
| Clusters of 2×2 or larger cooperators can grow for $b<2$ (mechanism) | Survival tracks initial clustering; stable cluster size ≈25 cells | Consistent with, but does not directly test, the mechanism (2×2 blocks were not counted) |

The paper's statement concerns large lattices (200×200 to 400×400) and the asymptotic regime, whereas we used 100×100 and 300 generations, so the low-density failures above are not necessarily in conflict with it. Our results suggest that for small populations the claim should be qualified: the *attractor* is robust once cooperator nuclei survive, but *reaching* it depends on the initial spatial structure.

## 7. Limitations

- All experiments use a single lattice size (100×100), a single temptation value ($b=1.9$), fixed boundaries and 20 seeds per condition. The low-density failures may change with lattice size; we did not test this.
- Regime frequencies from 20 seeds are coarse (Section 3), and no formal significance tests or confidence intervals were computed. The error bars represent one SD across seeds.
- The regime labels are operational and depend on classifier thresholds. They are not a diagnostic of chaos.
- Means and SDs are poorly suited to the bimodal outcomes at $p(C)\le0.3$ and should not be read as typical values.
- The fixed 50-generation transient is shorter than the relaxation time of random lattices at $p(C)\le0.5$ (ensemble means are still above the attractor at generation 50), so their post-transient means partly include relaxation as well as the fixation outliers.
- Clustered generators were matched to the target density exactly for the Gaussian layouts but only approximately for Voronoi layouts. Clustering scale ($\sigma$) and initial assortativity are not varied independently of the generator type.
- The time series in Experiment 4 are single runs (seed 10) and illustrate rather than quantify the dynamics. The mechanism (survival through clustering) is an interpretation consistent with the data, not a causal test, and we did not measure 2×2 blocks directly.
- The excess of about 0.007 over the reference is consistent with the finite-lattice effect seen in the lattice-size experiment, but boundary effects were not isolated.

## 8. Conclusions

On a $100\times100$ lattice with $b=1.9$, the chaotic cooperation level reported by Nowak and May is reproduced closely whenever cooperators survive the first generations: $f_C\approx0.325$ (about 2% above $12\ln2-8$), with a mean cooperator cluster of about 25 cells and C–C assortativity of about 0.52. This outcome was reached in all 20 seeds for random initial densities $p(C)\ge0.7$ and for every clustered initial condition tested, at both $p(C)=0.5$ and $p(C)=0.15$.

For random initial conditions at $p(C)\le0.5$, however, a finite population frequently does not reach this attractor: depending on the seed, it ended in extinction, fixation or a frozen configuration (30% of runs at $p(C)=0.3$ and 95% at $p(C)=0.1$ did not reach chaotic coexistence). Averages over seeds then hide a bimodal distribution, and regime frequencies must be reported alongside means. Among the factors we varied, the initial spatial arrangement of cooperators at fixed density had the largest effect on survival: clustering raised chaotic survival at $p(C)=0.15$ from 25% to 100% and cut the between-seed SD about 250-fold.

These conclusions hold subject to the limitations above, in particular the single lattice size, the single value of $b$, and the modest number of seeds.

## Reference

Nowak, M. A., & May, R. M. (1992). *Evolutionary games and spatial chaos*. *Nature*, 359, 826–829. https://doi.org/10.1038/359826a0
