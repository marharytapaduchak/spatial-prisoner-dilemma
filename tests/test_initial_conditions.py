"""Unit tests for initial condition generators and spatial clustering metrics."""

import numpy as np
import pytest

from src.model import DEFECTOR

from src.initial_conditions import (
    generate_random_grid,
    generate_clustered_grid,
    generate_voronoi_clustered_grid,
    generate_single_defector_grid,
)

from src.metrics import (
    analyze_spatial_structure,
)

@pytest.mark.parametrize("fraction", [0.0, 0.1, 0.3, 0.5, 0.7, 0.9, 1.0])
def test_exact_cooperator_counts(fraction: float):
    """Random and Gaussian clustered grids must match exact target counts."""
    shape = (20, 30)
    expected = int(round(20 * 30 * fraction))

    rand_grid = generate_random_grid(shape, cooperation_fraction=fraction, seed=123, exact=True)
    clust_grid = generate_clustered_grid(shape, cooperation_fraction=fraction, seed=123)

    assert rand_grid.shape == shape
    assert rand_grid.dtype == np.uint8
    assert int(np.sum(rand_grid)) == expected

    assert clust_grid.shape == shape
    assert clust_grid.dtype == np.uint8
    assert int(np.sum(clust_grid)) == expected


def test_seed_reproducibility_and_variation():
    """Identical seeds must produce identical grids; distinct seeds must differ."""
    g1 = generate_random_grid((30, 30), cooperation_fraction=0.5, seed=7)
    g2 = generate_random_grid((30, 30), cooperation_fraction=0.5, seed=7)
    g3 = generate_random_grid((30, 30), cooperation_fraction=0.5, seed=8)

    np.testing.assert_array_equal(g1, g2)
    assert not np.array_equal(g1, g3)

    c1 = generate_clustered_grid((30, 30), cooperation_fraction=0.5, seed=7)
    c2 = generate_clustered_grid((30, 30), cooperation_fraction=0.5, seed=7)
    c3 = generate_clustered_grid((30, 30), cooperation_fraction=0.5, seed=8)

    np.testing.assert_array_equal(c1, c2)
    assert not np.array_equal(c1, c3)


def test_clustered_is_more_assortative_than_random():
    """Clustered grids should have significantly higher C-C assortativity and cluster sizes."""
    rand_grid = generate_random_grid((80, 80), cooperation_fraction=0.5, seed=42)
    clust_grid = generate_clustered_grid(
        (80, 80), cooperation_fraction=0.5, cluster_scale=4.0, seed=42
    )
    voronoi_grid = generate_voronoi_clustered_grid(
        (80, 80), cooperation_fraction=0.5, n_seeds=16, seed=42
    )

    rand_stats = analyze_spatial_structure(rand_grid)
    clust_stats = analyze_spatial_structure(clust_grid)
    voronoi_stats = analyze_spatial_structure(voronoi_grid)

    assert clust_stats["cc_assortativity"] > rand_stats["cc_assortativity"] + 0.2
    assert clust_stats["mean_cluster_size"] > rand_stats["mean_cluster_size"]

    assert voronoi_stats["cc_assortativity"] > rand_stats["cc_assortativity"] + 0.2
    assert voronoi_stats["mean_cluster_size"] > rand_stats["mean_cluster_size"]


def test_single_defector_grid():
    """Single defector grid must place one 0 at the exact center of a 1s lattice."""
    grid = generate_single_defector_grid((9, 9))
    assert grid.shape == (9, 9)
    assert grid[4, 4] == DEFECTOR
    assert int(np.sum(grid)) == 80


def test_invalid_generator_inputs():
    """Invalid shapes, fractions, or boundary strings should raise ValueError."""
    with pytest.raises(ValueError):
        generate_random_grid((0, 10), cooperation_fraction=0.5)
    with pytest.raises(ValueError):
        generate_random_grid((10, 10), cooperation_fraction=1.2)
    with pytest.raises(ValueError):
        generate_clustered_grid((10, 10), cooperation_fraction=0.5, cluster_scale=-1.0)
    with pytest.raises(ValueError):
        generate_clustered_grid((10, 10), cooperation_fraction=0.5, boundary="torus")
