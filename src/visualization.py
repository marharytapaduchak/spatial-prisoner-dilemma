"""Visualization tools for spatial evolutionary games."""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.patches import Patch

from .model import COOPERATOR, DEFECTOR
from .simulation import SpatialSnapshot, SimulationResult


# Transition identifiers.
STABLE_COOPERATOR = 0
STABLE_DEFECTOR = 1
COOPERATOR_TO_DEFECTOR = 2
DEFECTOR_TO_COOPERATOR = 3


# Four-color representation used in the original paper.
TRANSITION_COLORS = [
    "#0000FF",  # Stable cooperator
    "#FF0000",  # Stable defector
    "#FFFF00",  # Cooperator to defector
    "#00B000",  # Defector to cooperator
]

TRANSITION_LABELS = [
    "C → C",
    "D → D",
    "C → D",
    "D → C",
]

TRANSITION_CMAP = ListedColormap(TRANSITION_COLORS)

TRANSITION_NORM = BoundaryNorm(
    boundaries=np.arange(-0.5, 4.5, 1),
    ncolors=TRANSITION_CMAP.N,
)


def encode_transitions(
    previous: np.ndarray,
    current: np.ndarray,
) -> np.ndarray:
    """Encode strategy transitions using four integer states."""

    previous = np.asarray(previous)
    current = np.asarray(current)

    if previous.shape != current.shape:
        raise ValueError(
            "Previous and current states must have the same shape."
        )

    if previous.ndim != 2 or previous.size == 0:
        raise ValueError(
            "Lattice states must be non-empty 2D arrays."
        )

    if not np.all(np.isin(previous, [DEFECTOR, COOPERATOR])):
        raise ValueError("Invalid previous lattice state.")

    if not np.all(np.isin(current, [DEFECTOR, COOPERATOR])):
        raise ValueError("Invalid current lattice state.")

    transitions = np.empty(
        current.shape,
        dtype=np.uint8,
    )

    transitions[
        (previous == COOPERATOR) &
        (current == COOPERATOR)
    ] = STABLE_COOPERATOR

    transitions[
        (previous == DEFECTOR) &
        (current == DEFECTOR)
    ] = STABLE_DEFECTOR

    transitions[
        (previous == COOPERATOR) &
        (current == DEFECTOR)
    ] = COOPERATOR_TO_DEFECTOR

    transitions[
        (previous == DEFECTOR) &
        (current == COOPERATOR)
    ] = DEFECTOR_TO_COOPERATOR

    return transitions


def transition_legend() -> list[Patch]:
    """Create legend entries for all strategy transitions."""

    return [
        Patch(
            facecolor=color,
            edgecolor="black",
            linewidth=0.4,
            label=label,
        )
        for color, label in zip(
            TRANSITION_COLORS,
            TRANSITION_LABELS,
        )
    ]


def plot_snapshot(
    snapshot: SpatialSnapshot,
    ax=None,
    title: str | None = None,
    show_legend: bool = True,
):
    """Visualize a spatial snapshot using four colors."""

    if ax is None:
        _, ax = plt.subplots(figsize=(6, 6))

    transitions = encode_transitions(
        snapshot.previous,
        snapshot.current,
    )

    ax.imshow(
        transitions,
        cmap=TRANSITION_CMAP,
        norm=TRANSITION_NORM,
        interpolation="nearest",
        aspect="equal",
    )

    if title is None:
        title = f"Generation {snapshot.generation}"

    ax.set_title(title)
    ax.axis("off")

    if show_legend:
        ax.legend(
            handles=transition_legend(),
            loc="upper center",
            bbox_to_anchor=(0.5, -0.03),
            ncol=4,
            frameon=False,
        )

    return ax


def plot_snapshots(
    result: SimulationResult,
    generations: list[int] | None = None,
    ncols: int = 2,
    figsize: tuple[float, float] | None = None,
    title: str | None = None,
):
    """Visualize multiple snapshots in a single figure."""

    if generations is None:
        generations = sorted(result.snapshots)

    generations = list(generations)

    if not generations:
        raise ValueError("No snapshots were selected.")

    if ncols < 1:
        raise ValueError("Number of columns must be positive.")

    for generation in generations:
        if generation not in result.snapshots:
            raise ValueError(
                f"Snapshot {generation} is not available."
            )

    ncols = min(ncols, len(generations))

    nrows = (
        len(generations) + ncols - 1
    ) // ncols

    if figsize is None:
        figsize = (5 * ncols, 5 * nrows)

    fig, axes = plt.subplots(
        nrows,
        ncols,
        figsize=figsize,
        squeeze=False,
    )

    for ax, generation in zip(
        axes.flat,
        generations,
    ):
        plot_snapshot(
            result.snapshots[generation],
            ax=ax,
            show_legend=False,
        )

    for ax in list(axes.flat)[len(generations):]:
        ax.axis("off")

    fig.legend(
        handles=transition_legend(),
        loc="lower center",
        ncol=4,
        frameon=False,
    )

    if title is not None:
        fig.suptitle(
            title,
            fontsize=16,
        )

    fig.tight_layout(
        rect=[0, 0.05, 1, 0.95],
    )

    return fig, axes


def plot_cooperation_history(
    result: SimulationResult,
    ax=None,
    transient: int | None = None,
    reference: float | None = None,
    title: str = "Cooperation over time",
):
    """Plot the evolution of the cooperation fraction."""

    if ax is None:
        _, ax = plt.subplots(figsize=(10, 5))

    ax.plot(
        result.generations,
        result.cooperation_history,
        color="royalblue",
        linewidth=1.8,
        label="Cooperation fraction",
    )

    if transient is not None:
        mean = result.mean_cooperation(transient)

        if transient > 0:
            ax.axvspan(
                0,
                transient,
                color="gray",
                alpha=0.12,
                label="Transient period",
            )

        ax.hlines(
            mean,
            xmin=transient,
            xmax=result.generations[-1],
            color="darkorange",
            linestyle="--",
            linewidth=1.5,
            label=f"Mean cooperation = {mean:.4f}",
        )

    if reference is not None:
        ax.axhline(
            reference,
            color="darkgreen",
            linestyle=":",
            linewidth=1.8,
            label=f"Reference = {reference:.4f}",
        )

    ax.set_xlabel("Generation")
    ax.set_ylabel("Cooperation fraction")
    ax.set_title(title)

    if result.generations[-1] > 0:
        ax.set_xlim(0, result.generations[-1])

    ax.set_ylim(0, 1.05)

    ax.grid(alpha=0.2)
    ax.legend()

    return ax


def save_figure(
    fig,
    path: str | Path,
    dpi: int = 300,
) -> None:
    """Save a figure with publication-quality resolution."""

    path = Path(path)

    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    fig.savefig(
        path,
        dpi=dpi,
        bbox_inches="tight",
        facecolor="white",
    )
