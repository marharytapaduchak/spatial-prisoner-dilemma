import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree

from .model import COOPERATOR, DEFECTOR


def _validate_grid_params(
    shape: tuple[int, int] | int,
    cooperation_fraction: float,
) -> tuple[int, int]:
    """Validate grid shape and initial cooperation fraction."""
    if isinstance(shape, (int, np.integer)):
        shape = (int(shape), int(shape))
    elif (
        isinstance(shape, tuple)
        and len(shape) == 2
        and all(isinstance(dim, (int, np.integer)) for dim in shape)
    ):
        shape = (int(shape[0]), int(shape[1]))
    else:
        raise ValueError("Shape must be an integer or a (rows, cols) tuple.")

    if shape[0] <= 0 or shape[1] <= 0:
        raise ValueError("Grid dimensions must be positive.")

    if not np.isfinite(cooperation_fraction) or not (0.0 <= cooperation_fraction <= 1.0):
        raise ValueError("cooperation_fraction must be between 0.0 and 1.0.")

    return shape


def generate_random_grid(
    shape: tuple[int, int] | int,
    cooperation_fraction: float = 0.5,
    seed: int | None = None,
    exact: bool = True,
) -> np.ndarray:
    """Generate a uniformly random lattice of cooperators and defectors.

    Args:
        shape: Lattice size as (rows, cols) or single integer N for N x N.
        cooperation_fraction: Target fraction of cooperators in [0.0, 1.0].
        seed: Random seed for reproducibility.
        exact: If True, assigns the exact integer count round(N_cells * p(C))
            so comparisons at identical p(C) have zero initial count variance.
    """
    rows, cols = _validate_grid_params(shape, cooperation_fraction)
    rng = np.random.default_rng(seed)
    total_cells = rows * cols

    if exact:
        n_cooperators = round(total_cells * cooperation_fraction)
        flat_grid = np.full(total_cells, DEFECTOR, dtype=np.uint8)
        cooperator_indices = rng.choice(
            total_cells,
            size=n_cooperators,
            replace=False,
        )
        flat_grid[cooperator_indices] = COOPERATOR
        return flat_grid.reshape((rows, cols))

    return (rng.random((rows, cols)) < cooperation_fraction).astype(np.uint8)


def generate_clustered_grid(
    shape: tuple[int, int] | int,
    cooperation_fraction: float = 0.5,
    cluster_scale: float = 4.0,
    boundary: str = "fixed",
    seed: int | None = None,
) -> np.ndarray:
    """Generate a spatially clustered lattice using a smoothed random field.

    Produces smooth, organic spatial patches while preserving the exact
    initial cooperator count round(N_cells * cooperation_fraction).

    Args:
        shape: Lattice size as (rows, cols) or single integer N for N x N.
        cooperation_fraction: Target fraction of cooperators in [0.0, 1.0].
        cluster_scale: Gaussian smoothing sigma controlling patch size.
            Larger values produce fewer, larger contiguous clusters.
        boundary: 'fixed' (reflect padding) or 'periodic' (wrap padding).
        seed: Random seed for reproducibility.
    """
    rows, cols = _validate_grid_params(shape, cooperation_fraction)

    if not np.isfinite(cluster_scale) or cluster_scale <= 0:
        raise ValueError("cluster_scale must be positive.")

    if boundary not in ("fixed", "periodic"):
        raise ValueError("Unsupported boundary condition.")

    rng = np.random.default_rng(seed)
    total_cells = rows * cols
    n_cooperators = round(total_cells * cooperation_fraction)

    if n_cooperators == 0:
        return np.full((rows, cols), DEFECTOR, dtype=np.uint8)
    if n_cooperators == total_cells:
        return np.full((rows, cols), COOPERATOR, dtype=np.uint8)

    noise = rng.standard_normal((rows, cols))
    filter_mode = "wrap" if boundary == "periodic" else "reflect"
    smoothed = gaussian_filter(noise, sigma=cluster_scale, mode=filter_mode)

    # Select the top n_cooperators highest values to enforce exact p(C)
    flat_order = np.argsort(smoothed.ravel())
    flat_grid = np.full(total_cells, DEFECTOR, dtype=np.uint8)
    flat_grid[flat_order[-n_cooperators:]] = COOPERATOR

    return flat_grid.reshape((rows, cols))


def generate_voronoi_clustered_grid(
    shape: tuple[int, int] | int,
    cooperation_fraction: float = 0.5,
    n_seeds: int = 20,
    seed: int | None = None,
) -> np.ndarray:
    """Generate polygonal spatial territories via Voronoi tessellation.

    Useful as an alternative sharp-edged clustering baseline alongside
    generate_clustered_grid.
    """
    rows, cols = _validate_grid_params(shape, cooperation_fraction)

    if n_seeds < 2:
        raise ValueError("n_seeds must be at least 2.")

    rng = np.random.default_rng(seed)
    seed_coords = np.column_stack([
        rng.uniform(0, rows, size=n_seeds),
        rng.uniform(0, cols, size=n_seeds),
    ])

    n_coop_seeds = int(round(n_seeds * cooperation_fraction))
    seed_strategies = np.full(n_seeds, DEFECTOR, dtype=np.uint8)
    coop_seed_ids = rng.choice(n_seeds, size=n_coop_seeds, replace=False)
    seed_strategies[coop_seed_ids] = COOPERATOR

    yy, xx = np.indices((rows, cols))
    grid_coords = np.column_stack([yy.ravel(), xx.ravel()])

    tree = cKDTree(seed_coords)
    _, nearest_seed = tree.query(grid_coords, workers=-1)

    return seed_strategies[nearest_seed].reshape((rows, cols))


def generate_single_defector_grid(
    shape: tuple[int, int] | int = (99, 99),
) -> np.ndarray:
    """Generate a cooperative lattice with a single defector at the center."""
    rows, cols = _validate_grid_params(shape, 1.0)
    grid = np.full((rows, cols), COOPERATOR, dtype=np.uint8)
    grid[rows // 2, cols // 2] = DEFECTOR
    return grid
