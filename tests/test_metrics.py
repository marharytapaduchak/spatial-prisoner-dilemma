import numpy as np
import pytest

from src.model import COOPERATOR

from src.metrics import (
    cc_neighbor_pair_fraction,
    cooperator_cluster_stats,
    analyze_spatial_structure,
)

def test_handcrafted_cc_edges_fixed_boundary():
    """Verify exact C-C edge count on a 3x3 lattice with a 2x2 cooperator block.

    Grid:
      1 1 0
      1 1 0
      0 0 0
    On a 3x3 fixed grid, total undirected 8-neighbor edges =
      6 (horizontal) + 6 (vertical) + 4 (SE diagonal) + 4 (SW diagonal) = 20.
    The 2x2 block of 1s has 2 horizontal + 2 vertical + 1 SE + 1 SW = 6 C-C edges.
    """
    grid = np.array([
        [1, 1, 0],
        [1, 1, 0],
        [0, 0, 0],
    ], dtype=np.uint8)

    result = cc_neighbor_pair_fraction(grid, boundary="fixed")
    assert result["cc_edge_fraction_total"] == pytest.approx(6 / 20)


def test_edge_cases_all_defectors_and_all_cooperators():
    """All-D and all-C grids should return clean boundary values without division by zero."""
    all_d = np.zeros((6, 6), dtype=np.uint8)
    all_c = np.ones((6, 6), dtype=np.uint8)

    stats_d = analyze_spatial_structure(all_d, boundary="fixed")
    assert stats_d["cooperation_fraction"] == 0.0
    assert stats_d["cc_edge_fraction_total"] == 0.0
    assert stats_d["cc_assortativity"] == 0.0
    assert stats_d["num_clusters"] == 0
    assert stats_d["mean_cluster_size"] == 0.0
    assert stats_d["max_cluster_size"] == 0

    stats_c = analyze_spatial_structure(all_c, boundary="periodic")
    assert stats_c["cooperation_fraction"] == 1.0
    assert stats_c["cc_edge_fraction_total"] == 1.0
    assert stats_c["cc_assortativity"] == 1.0
    assert stats_c["num_clusters"] == 1
    assert stats_c["mean_cluster_size"] == 36.0
    assert stats_c["max_cluster_size"] == 36
    assert stats_c["largest_cluster_fraction"] == 1.0


def test_moore_connectivity_and_periodic_wrapping():
    """Opposite corners should be separate under fixed boundaries, merged under periodic."""
    grid = np.zeros((4, 4), dtype=np.uint8)
    grid[0, 0] = COOPERATOR
    grid[3, 3] = COOPERATOR  # Wraps diagonally to (0, 0) under 8-neighbor periodic rules

    fixed_stats = cooperator_cluster_stats(grid, boundary="fixed")
    assert fixed_stats["num_clusters"] == 2
    assert fixed_stats["mean_cluster_size"] == 1.0
    assert fixed_stats["max_cluster_size"] == 1

    periodic_stats = cooperator_cluster_stats(grid, boundary="periodic")
    assert periodic_stats["num_clusters"] == 1
    assert periodic_stats["mean_cluster_size"] == 2.0
    assert periodic_stats["max_cluster_size"] == 2
    assert periodic_stats["largest_cluster_fraction"] == 1.0


def test_metrics_reject_invalid_grids():
    """Metrics should reject 1D arrays or non-binary values."""
    with pytest.raises(ValueError):
        analyze_spatial_structure(np.array([1, 0, 1]))
    with pytest.raises(ValueError):
        analyze_spatial_structure(np.array([[0, 2], [1, 0]]))
