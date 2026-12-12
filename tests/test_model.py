"""Tests for the core spatial prisoner's dilemma model."""

import numpy as np
import pytest

from src.model import SpatialPrisonersDilemma


def reference_neighbors(grid, row, col, boundary, include_self=True):
    """Enumerate local positions without vectorized filters."""
    rows, cols = grid.shape
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if not include_self and dr == dc == 0:
                continue
            r, c = row + dr, col + dc
            if boundary == 'periodic':
                yield r % rows, c % cols
            elif 0 <= r < rows and 0 <= c < cols:
                yield r, c


def reference_step(grid, b, boundary, self_interaction):
    """Compute one synchronous generation using explicit loops."""
    payoffs = np.zeros(grid.shape, dtype=float)
    for r, c in np.ndindex(grid.shape):
        for nr, nc in reference_neighbors(grid, r, c, boundary, self_interaction):
            if grid[nr, nc] == 1:
                payoffs[r, c] += 1 if grid[r, c] == 1 else b
    next_grid = grid.copy()
    for r, c in np.ndindex(grid.shape):
        neighbors = list(reference_neighbors(grid, r, c, boundary))
        best = max(payoffs[nr, nc] for nr, nc in neighbors)
        winners = {grid[nr, nc] for nr, nc in neighbors
                   if np.isclose(payoffs[nr, nc], best, rtol=0, atol=1e-12)}
        if len(winners) == 1:
            next_grid[r, c] = winners.pop()
    return payoffs, next_grid


@pytest.mark.parametrize('boundary, expected', [('fixed', 4), ('periodic', 9)])
@pytest.mark.parametrize('self_interaction', [True, False])
def test_corner_counts(boundary, expected, self_interaction):
    model = SpatialPrisonersDilemma(np.ones((5, 5)), boundary=boundary,
                                   self_interaction=self_interaction)
    assert model.count_cooperators()[0, 0] == expected - (not self_interaction)
    assert model.count_cooperators()[2, 2] == 9 - (not self_interaction)


def test_single_defector():
    grid = np.ones((3, 3), dtype=np.uint8)
    grid[1, 1] = 0
    model = SpatialPrisonersDilemma(grid, b=1.9)
    np.testing.assert_array_equal(model.count_cooperators(), [[3,5,3],[5,8,5],[3,5,3]])
    np.testing.assert_allclose(model.calculate_payoffs(), [[3,5,3],[5,15.2,5],[3,5,3]])
    np.testing.assert_array_equal(model.step(), np.zeros((3, 3)))
    assert model.generation == 1


@pytest.mark.parametrize('strategy', [0, 1])
def test_homogeneous_population(strategy):
    grid = np.full((5, 5), strategy, dtype=np.uint8)
    model = SpatialPrisonersDilemma(grid)
    for _ in range(10):
        np.testing.assert_array_equal(model.step(), grid)


def test_tie_preserves_current_strategy():
    grid = np.array([[1,0,1],[0,1,0],[1,0,1]])
    model = SpatialPrisonersDilemma(grid)
    np.testing.assert_array_equal(model.update_strategies(np.ones(grid.shape)), grid)


@pytest.mark.parametrize('b', [1.3, 1.75, 1.8, 1.9, 2.0, 2.1])
@pytest.mark.parametrize('boundary', ['fixed', 'periodic'])
@pytest.mark.parametrize('self_interaction', [True, False])
@pytest.mark.parametrize('seed', [0, 42])
def test_against_reference(b, boundary, self_interaction, seed):
    grid = np.random.default_rng(seed).integers(0, 2, (7, 9), dtype=np.uint8)
    model = SpatialPrisonersDilemma(grid, b, self_interaction, boundary)
    for _ in range(5):
        payoffs, grid = reference_step(grid, b, boundary, self_interaction)
        np.testing.assert_allclose(model.calculate_payoffs(), payoffs)
        np.testing.assert_array_equal(model.step(), grid)


def test_state_copy_and_reset():
    grid = np.ones((5, 5), dtype=np.uint8)
    model = SpatialPrisonersDilemma(grid)
    grid[:] = 0
    assert model.cooperation_fraction == 1
    state = model.get_state()
    state[:] = 0
    assert model.cooperation_fraction == 1
    model.step()
    model.reset(grid)
    assert model.generation == 0
    assert model.cooperation_fraction == 0


@pytest.mark.parametrize('grid', [[], [0,1], [[2]], [[-1]], [[np.nan]]])
def test_invalid_grid(grid):
    with pytest.raises(ValueError):
        SpatialPrisonersDilemma(grid)


@pytest.mark.parametrize('b', [0, 1, np.inf, np.nan])
def test_invalid_b(b):
    with pytest.raises(ValueError):
        SpatialPrisonersDilemma(np.ones((3, 3)), b=b)


def test_invalid_boundary():
    with pytest.raises(ValueError):
        SpatialPrisonersDilemma(np.ones((3, 3)), boundary='invalid')
