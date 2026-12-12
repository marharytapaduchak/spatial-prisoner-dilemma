"""Multi-seed experiment runner and statistical analysis for spatial games."""

from dataclasses import dataclass, field
from pathlib import Path
from collections.abc import Callable, Iterable

import numpy as np
import pandas as pd
from tqdm.auto import tqdm

from .initial_conditions import (
    generate_clustered_grid,
    generate_random_grid,
)
from .metrics import analyze_spatial_structure
from .simulation import SimulationResult, run_simulation


GridGenerator = Callable[[int], np.ndarray]


def classify_regime(
    cooperation_history: np.ndarray,
    transient: int = 50,
    extinction_tol: float = 1e-4,
    static_std_tol: float = 1e-4,
) -> str:
    """Classify the post-transient dynamical regime of a simulation run.

    Categories:
        - 'all_defectors': Cooperators went extinct (f_C <= extinction_tol).
        - 'all_cooperators': Defectors went extinct (f_C >= 1 - extinction_tol).
        - 'static_or_frozen': Non-trivial coexistence with virtually zero
          temporal variance (frozen networks/clusters).
        - 'chaotic_coexistence': Sustained coexistence with ongoing temporal
          fluctuations (e.g., f_C oscillating around ~0.318).
    """
    if not 0 <= transient < len(cooperation_history):
        raise ValueError("transient must be within the simulation history range.")

    tail = cooperation_history[transient:]
    final_fc = float(tail[-1])
    tail_std = float(np.std(tail))

    if final_fc <= extinction_tol:
        return "all_defectors"
    if final_fc >= 1.0 - extinction_tol:
        return "all_cooperators"
    if tail_std <= static_std_tol:
        return "static_or_frozen"
    return "chaotic_coexistence"


@dataclass
class MultiSeedBatchResult:
    """Container for repeated simulation runs across multiple random seeds."""

    label: str
    seeds: list[int]
    generations: int
    transient: int
    b: float
    boundary: str
    self_interaction: bool

    runs_df: pd.DataFrame

    cooperation_histories: np.ndarray

    results: list[SimulationResult] = field(default_factory=list)

    @property
    def generation_axis(self) -> np.ndarray:
        """Return array of generation indices [0, ..., generations]."""
        return np.arange(self.generations + 1, dtype=np.int64)

    @property
    def mean_trajectory(self) -> np.ndarray:
        """Mean cooperation fraction across seeds at each generation."""
        return np.mean(self.cooperation_histories, axis=0)

    @property
    def std_trajectory(self) -> np.ndarray:
        """Standard deviation of cooperation across seeds at each generation."""
        ddof = 1 if len(self.seeds) > 1 else 0
        return np.std(self.cooperation_histories, axis=0, ddof=ddof)

    def trajectory_dataframe(self) -> pd.DataFrame:
        """Return generation-by-generation mean and std across seeds."""
        mean = self.mean_trajectory
        std = self.std_trajectory
        return pd.DataFrame({
            "label": self.label,
            "generation": self.generation_axis,
            "mean_cooperation": mean,
            "std_cooperation": std,
            "ci95_low": np.clip(mean - 1.96 * std / np.sqrt(len(self.seeds)), 0.0, 1.0),
            "ci95_high": np.clip(mean + 1.96 * std / np.sqrt(len(self.seeds)), 0.0, 1.0),
        })

    def regime_frequencies(self) -> pd.DataFrame:
        """Return counts and proportions of each final dynamical regime."""
        counts = self.runs_df["regime"].value_counts()
        props = self.runs_df["regime"].value_counts(normalize=True)
        return pd.DataFrame({
            "label": self.label,
            "regime": counts.index,
            "count": counts.values,
            "frequency": props.values,
        }).reset_index(drop=True)

    def summary(self) -> dict:
        """Compute aggregate statistics (mean ± std) across all seeds."""
        ddof = 1 if len(self.seeds) > 1 else 0
        regime_props = self.runs_df["regime"].value_counts(normalize=True).to_dict()

        stats = {
            "label": self.label,
            "n_seeds": len(self.seeds),
            "b": self.b,
            "generations": self.generations,
            "transient": self.transient,
            "initial_coop_mean": float(self.runs_df["initial_cooperation"].mean()),
            "final_coop_mean": float(self.runs_df["final_cooperation"].mean()),
            "final_coop_std": float(self.runs_df["final_cooperation"].std(ddof=ddof)),
            "post_transient_coop_mean": float(self.runs_df["post_transient_mean"].mean()),
            "post_transient_coop_std": float(self.runs_df["post_transient_mean"].std(ddof=ddof)),
            "init_assortativity_mean": float(self.runs_df["init_cc_assortativity"].mean()),
            "final_assortativity_mean": float(self.runs_df["final_cc_assortativity"].mean()),
            "final_assortativity_std": float(self.runs_df["final_cc_assortativity"].std(ddof=ddof)),
            "init_mean_cluster_size": float(self.runs_df["init_mean_cluster_size"].mean()),
            "final_mean_cluster_size": float(self.runs_df["final_mean_cluster_size"].mean()),
            "final_mean_cluster_size_std": float(
                self.runs_df["final_mean_cluster_size"].std(ddof=ddof)
            ),
        }

        for regime_name in (
            "chaotic_coexistence",
            "static_or_frozen",
            "all_defectors",
            "all_cooperators",
        ):
            stats[f"freq_{regime_name}"] = float(regime_props.get(regime_name, 0.0))

        return stats

    def save(self, output_dir: str | Path) -> None:
        """Save per-seed runs, mean trajectory, and raw histories to disk."""
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        safe_name = self.label.replace(" ", "_").replace("=", "").replace("/", "_")

        self.runs_df.to_csv(out / f"{safe_name}_runs.csv", index=False)
        self.trajectory_dataframe().to_csv(out / f"{safe_name}_trajectory.csv", index=False)
        np.savez_compressed(
            out / f"{safe_name}_histories.npz",
            seeds=np.array(self.seeds, dtype=np.int64),
            generations=self.generation_axis,
            cooperation_histories=self.cooperation_histories,
        )


def run_multiseed_experiment(
    label: str,
    grid_generator: GridGenerator,
    seeds: Iterable[int],
    generations: int = 300,
    transient: int = 50,
    b: float = 1.9,
    self_interaction: bool = True,
    boundary: str = "fixed",
    keep_results: bool = False,
    show_progress: bool = True,
) -> MultiSeedBatchResult:
    """Run a spatial game configuration across multiple seeds and log metrics.

    Args:
        label: Human-readable identifier for this condition (e.g. 'random_p0.5').
        grid_generator: Callable accepting an integer seed and returning a 2D grid.
        seeds: Iterable of integer random seeds (e.g. range(20)).
        generations: Number of simulation steps per run.
        transient: Burn-in generations excluded when computing steady-state mean.
        b: Temptation payoff parameter for defectors.
        self_interaction: Whether agents play with themselves.
        boundary: 'fixed' or 'periodic'.
        keep_results: Whether to retain full SimulationResult objects in memory.
        show_progress: Whether to display a tqdm progress bar across seeds.
    """
    seed_list = [int(s) for s in seeds]
    if not seed_list:
        raise ValueError("seeds must contain at least one seed.")

    if not 0 <= transient <= generations:
        raise ValueError("transient must be between 0 and generations.")

    histories = np.empty((len(seed_list), generations + 1), dtype=np.float64)
    records: list[dict] = []
    stored_results: list[SimulationResult] = []

    iterator = tqdm(
        enumerate(seed_list),
        total=len(seed_list),
        desc=label,
        unit="seed",
        disable=not show_progress,
    )

    for idx, seed in iterator:
        initial_grid = grid_generator(seed)
        init_metrics = analyze_spatial_structure(initial_grid, boundary=boundary)

        sim_result = run_simulation(
            initial_grid=initial_grid,
            generations=generations,
            b=b,
            self_interaction=self_interaction,
            boundary=boundary,
            show_progress=False,
        )

        final_metrics = analyze_spatial_structure(
            sim_result.final_grid,
            boundary=boundary,
        )
        regime = classify_regime(
            sim_result.cooperation_history,
            transient=transient,
        )

        histories[idx] = sim_result.cooperation_history

        record = {
            "label": label,
            "seed": seed,
            "b": b,
            "generations": generations,
            "transient": transient,
            "initial_cooperation": sim_result.initial_cooperation,
            "final_cooperation": sim_result.final_cooperation,
            "post_transient_mean": sim_result.mean_cooperation(transient=transient),
            "post_transient_std": sim_result.std_cooperation(transient=transient),
            "regime": regime,
        }

        for k, v in init_metrics.items():
            record[f"init_{k}"] = v
        for k, v in final_metrics.items():
            record[f"final_{k}"] = v

        records.append(record)

        if keep_results:
            stored_results.append(sim_result)

    return MultiSeedBatchResult(
        label=label,
        seeds=seed_list,
        generations=generations,
        transient=transient,
        b=b,
        boundary=boundary,
        self_interaction=self_interaction,
        runs_df=pd.DataFrame(records),
        cooperation_histories=histories,
        results=stored_results,
    )


def summarize_batches(batches: Iterable[MultiSeedBatchResult]) -> pd.DataFrame:
    """Combine aggregate summary rows from multiple MultiSeedBatchResult runs."""
    return pd.DataFrame([batch.summary() for batch in batches])



def run_initial_fraction_sweep(
    fractions: Iterable[float] = (0.1, 0.3, 0.5, 0.7, 0.9),
    shape: tuple[int, int] | int = (100, 100),
    seeds: Iterable[int] = range(20),
    generations: int = 300,
    transient: int = 50,
    b: float = 1.9,
    boundary: str = "fixed",
) -> tuple[dict[float, MultiSeedBatchResult], pd.DataFrame]:
    """Execute Experiment 1 & 3: sweep initial p(C) across multiple seeds."""
    seed_list = list(seeds)
    batches: dict[float, MultiSeedBatchResult] = {}

    for p_c in fractions:
        batches[p_c] = run_multiseed_experiment(
            label=f"random_pC={p_c}",
            grid_generator=lambda s, p=p_c: generate_random_grid(
                shape=shape,
                cooperation_fraction=p,
                seed=s,
                exact=True,
            ),
            seeds=seed_list,
            generations=generations,
            transient=transient,
            b=b,
            boundary=boundary,
        )

    return batches, summarize_batches(batches.values())


def run_random_vs_clustered_comparison(
    cooperation_fraction: float = 0.5,
    cluster_scales: Iterable[float] = (2.0, 4.0, 8.0),
    shape: tuple[int, int] | int = (100, 100),
    seeds: Iterable[int] = range(20),
    generations: int = 300,
    transient: int = 50,
    b: float = 1.9,
    boundary: str = "fixed",
) -> tuple[dict[str, MultiSeedBatchResult], pd.DataFrame]:
    """Execute Experiment 2 & 4: compare random vs clustered layouts at fixed p(C)."""
    seed_list = list(seeds)
    batches: dict[str, MultiSeedBatchResult] = {}

    batches["random"] = run_multiseed_experiment(
        label=f"random_pC={cooperation_fraction}",
        grid_generator=lambda s: generate_random_grid(
            shape=shape,
            cooperation_fraction=cooperation_fraction,
            seed=s,
            exact=True,
        ),
        seeds=seed_list,
        generations=generations,
        transient=transient,
        b=b,
        boundary=boundary,
    )

    for scale in cluster_scales:
        key = f"clustered_sigma={scale}"
        batches[key] = run_multiseed_experiment(
            label=f"{key}_pC={cooperation_fraction}",
            grid_generator=lambda s, sig=scale: generate_clustered_grid(
                shape=shape,
                cooperation_fraction=cooperation_fraction,
                cluster_scale=sig,
                boundary=boundary,
                seed=s,
            ),
            seeds=seed_list,
            generations=generations,
            transient=transient,
            b=b,
            boundary=boundary,
        )

    return batches, summarize_batches(batches.values())
