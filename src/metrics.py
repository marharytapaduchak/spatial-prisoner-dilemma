import numpy as np
from scipy.ndimage import label

from .model import COOPERATOR, DEFECTOR, MOORE_KERNEL


def _validate_lattice(grid: np.ndarray) -> np.ndarray:
    """Validate that input is a non-empty 2D binary lattice."""
    grid = np.asarray(grid)
    if grid.ndim != 2 or grid.size == 0:
        raise ValueError("The grid must be a non-empty 2D array.")
    if not np.all(np.isin(grid, [DEFECTOR, COOPERATOR])):
        raise ValueError("The grid must contain only 0 and 1.")
    return grid


def cc_neighbor_pair_fraction(
    grid: np.ndarray,
    boundary: str = "fixed",
) -> dict[str, float]:
    """Compute fractions of C-C adjacent neighbor pairs (8-neighbor Moore).

    Returns:
        Dictionary containing:
            - 'cc_edge_fraction_total': Fraction of all lattice neighbor edges
              that connect two cooperators (C-C).
            - 'cc_assortativity': Among all edges attached to at least one
              cooperator, the fraction that connect to another cooperator
              (measures local cooperator clustering independent of total p(C)).
    """
    grid = _validate_lattice(grid)
    if boundary not in ("fixed", "periodic"):
        raise ValueError("Unsupported boundary condition.")

    is_coop = (grid == COOPERATOR)
    rows, cols = grid.shape

    offsets = [
        (0, 1),
        (1, 0),
        (1, 1),
        (1, -1),
    ]

    cc_edges = 0
    total_edges = 0
    coop_incident_edges = 0

    for dr, dc in offsets:
        if boundary == "periodic":
            shifted = np.roll(is_coop, shift=(-dr, -dc), axis=(0, 1))
            valid_pairs = is_coop.size
            cc_edges += int(np.sum(is_coop & shifted))
            coop_incident_edges += int(np.sum(is_coop | shifted))
            total_edges += valid_pairs
        else:
            r_src = slice(0, rows - dr)
            r_dst = slice(dr, rows)

            if dc >= 0:
                c_src = slice(0, cols - dc)
                c_dst = slice(dc, cols)
            else:
                c_src = slice(-dc, cols)
                c_dst = slice(0, cols + dc)

            a = is_coop[r_src, c_src]
            b = is_coop[r_dst, c_dst]

            cc_edges += int(np.sum(a & b))
            coop_incident_edges += int(np.sum(a | b))
            total_edges += a.size

    cc_edge_fraction_total = cc_edges / total_edges if total_edges > 0 else 0.0
    cc_assortativity = (
        cc_edges / coop_incident_edges if coop_incident_edges > 0 else 0.0
    )

    return {
        "cc_edge_fraction_total": float(cc_edge_fraction_total),
        "cc_assortativity": float(cc_assortativity),
    }


def cooperator_cluster_stats(
    grid: np.ndarray,
    boundary: str = "fixed",
) -> dict[str, float | int]:
    """Compute connected component statistics for cooperator clusters.

    Uses 8-neighbor Moore connectivity to match the game's interaction rules.
    """
    grid = _validate_lattice(grid)
    if boundary not in ("fixed", "periodic"):
        raise ValueError("Unsupported boundary condition.")

    is_coop = (grid == COOPERATOR).astype(np.int32)
    labeled, num_clusters = label(is_coop, structure=MOORE_KERNEL)

    if num_clusters == 0:
        return {
            "num_clusters": 0,
            "mean_cluster_size": 0.0, "max_cluster_size": 0, "largest_cluster_fraction": 0.0, }

    # Merge components that wrap across periodic borders
    if boundary == "periodic":
        parent = np.arange(num_clusters + 1)

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        rows, cols = labeled.shape
        for c in range(cols):
            top_lbl = labeled[0, c]
            if top_lbl > 0:
                for dc in (-1, 0, 1):
                    bot_lbl = labeled[rows - 1, (c + dc) % cols]
                    if bot_lbl > 0:
                        union(top_lbl, bot_lbl)

        for r in range(rows):
            left_lbl = labeled[r, 0]
            if left_lbl > 0:
                for dr in (-1, 0, 1):
                    right_lbl = labeled[(r + dr) % rows, cols - 1]
                    if right_lbl > 0:
                        union(left_lbl, right_lbl)

        roots = np.array([find(i) for i in range(num_clusters + 1)])
        labeled = roots[labeled]

    counts = np.bincount(labeled.ravel())[1:]
    cluster_sizes = counts[counts > 0]
    total_cooperators = int(np.sum(cluster_sizes))

    return {
        "num_clusters": int(cluster_sizes.size),
        "mean_cluster_size": float(np.mean(cluster_sizes)),
        "max_cluster_size": int(np.max(cluster_sizes)),
        "largest_cluster_fraction": float(np.max(cluster_sizes) / total_cooperators),
    }


def analyze_spatial_structure(
    grid: np.ndarray,
    boundary: str = "fixed",
) -> dict[str, float | int]:
    """Compute all spatial clustering metrics for a single lattice state."""
    grid = _validate_lattice(grid)
    metrics: dict[str, float | int] = {
        "cooperation_fraction": float(np.mean(grid)),
    }
    metrics.update(cc_neighbor_pair_fraction(grid, boundary=boundary))
    metrics.update(cooperator_cluster_stats(grid, boundary=boundary))
    return metrics
