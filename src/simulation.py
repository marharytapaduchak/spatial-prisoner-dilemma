"""Simulation engine for spatial evolutionary games."""

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd
from tqdm.auto import tqdm

from .model import SpatialPrisonersDilemma


@dataclass
class SpatialSnapshot:
    """Store the current and previous lattice states."""

    generation: int
    current: np.ndarray
    previous: np.ndarray


@dataclass
class SimulationResult:
    """Store the results and parameters of a simulation."""

    generations: np.ndarray
    cooperation_history: np.ndarray
    snapshots: dict[int, SpatialSnapshot]

    initial_grid: np.ndarray
    final_grid: np.ndarray

    b: float
    self_interaction: bool
    boundary: str

    @property
    def initial_cooperation(self) -> float:
        """Return the initial fraction of cooperators."""
        return float(self.cooperation_history[0])

    @property
    def final_cooperation(self) -> float:
        """Return the final fraction of cooperators."""
        return float(self.cooperation_history[-1])

    @property
    def grid_shape(self) -> tuple[int, int]:
        """Return the lattice dimensions."""
        return self.initial_grid.shape

    def _after_transient(
        self,
        transient: int,
    ) -> np.ndarray:
        """Return cooperation values after the transient period."""
        if not 0 <= transient <= self.generations[-1]:
            raise ValueError(
                "Transient must be within the simulation range."
            )

        return self.cooperation_history[transient:]

    def mean_cooperation(
        self,
        transient: int = 0,
    ) -> float:
        """Calculate mean cooperation after the transient period."""
        values = self._after_transient(transient)

        return float(np.mean(values))

    def std_cooperation(
        self,
        transient: int = 0,
    ) -> float:
        """Calculate temporal standard deviation of cooperation."""
        values = self._after_transient(transient)

        return float(np.std(values))

    def to_dataframe(self) -> pd.DataFrame:
        """Convert cooperation history to a DataFrame."""
        return pd.DataFrame({
            "generation": self.generations,
            "cooperation_fraction": self.cooperation_history,
        })

    def summary(
        self,
        transient: int = 0,
    ) -> dict:
        """Return simulation parameters and summary statistics."""
        return {
            "grid_rows": self.grid_shape[0],
            "grid_columns": self.grid_shape[1],
            "generations": int(self.generations[-1]),
            "b": self.b,
            "self_interaction": self.self_interaction,
            "boundary": self.boundary,
            "initial_cooperation": self.initial_cooperation,
            "final_cooperation": self.final_cooperation,
            "transient": transient,
            "mean_cooperation": self.mean_cooperation(transient),
            "std_cooperation": self.std_cooperation(transient),
        }

    def save_csv(
        self,
        path: str | Path,
    ) -> None:
        """Save cooperation history to a CSV file."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)

        self.to_dataframe().to_csv(path, index=False)

    def save_npz(
        self,
        path: str | Path,
    ) -> None:
        """Save simulation states and metadata to a compressed file."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)

        data = {
            "generations": self.generations,
            "cooperation_history": self.cooperation_history,
            "initial_grid": self.initial_grid,
            "final_grid": self.final_grid,
            "b": self.b,
            "self_interaction": self.self_interaction,
            "boundary": self.boundary,
            "snapshot_generations": np.array(
                sorted(self.snapshots),
                dtype=np.int64,
            ),
        }

        for generation, snapshot in self.snapshots.items():
            data[f"current_{generation}"] = snapshot.current
            data[f"previous_{generation}"] = snapshot.previous

        np.savez_compressed(path, **data)


def run_simulation(
    initial_grid: np.ndarray,
    generations: int,
    b: float = 1.9,
    self_interaction: bool = True,
    boundary: str = "fixed",
    snapshot_generations: Iterable[int] | None = None,
    show_progress: bool = False,
) -> SimulationResult:
    """Run a simulation and collect its results."""

    if not isinstance(generations, (int, np.integer)):
        raise TypeError("Generations must be an integer.")

    if generations < 0:
        raise ValueError("Generations must be non-negative.")

    requested_snapshots = (
        set(snapshot_generations)
        if snapshot_generations is not None
        else set()
    )

    for generation in requested_snapshots:
        if not isinstance(generation, (int, np.integer)):
            raise TypeError(
                "Snapshot generations must be integers."
            )

        if not 0 <= generation <= generations:
            raise ValueError(
                "Snapshot generation is outside the simulation range."
            )

    model = SpatialPrisonersDilemma(
        grid=initial_grid,
        b=b,
        self_interaction=self_interaction,
        boundary=boundary,
    )

    initial_state = model.get_state()

    generation_indices = np.arange(
        generations + 1,
        dtype=np.int64,
    )

    cooperation_history = np.empty(
        generations + 1,
        dtype=np.float64,
    )

    cooperation_history[0] = model.cooperation_fraction

    snapshots = {}

    if 0 in requested_snapshots:
        snapshots[0] = SpatialSnapshot(
            generation=0,
            current=initial_state.copy(),
            previous=initial_state.copy(),
        )

    iterator = range(1, generations + 1)

    if show_progress:
        iterator = tqdm(
            iterator,
            total=generations,
            desc="Running simulation",
            unit="generation",
        )

    for generation in iterator:

        if generation in requested_snapshots:
            previous_state = model.get_state()

        current_state = model.step()

        cooperation_history[generation] = (
            model.cooperation_fraction
        )

        if generation in requested_snapshots:
            snapshots[generation] = SpatialSnapshot(
                generation=generation,
                current=current_state,
                previous=previous_state,
            )

    return SimulationResult(
        generations=generation_indices,
        cooperation_history=cooperation_history,
        snapshots=snapshots,
        initial_grid=initial_state,
        final_grid=model.get_state(),
        b=model.b,
        self_interaction=model.self_interaction,
        boundary=model.boundary,
    )
