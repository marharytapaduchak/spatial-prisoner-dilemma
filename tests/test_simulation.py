"""Tests for simulation execution and result storage."""

import numpy as np
import pandas as pd
import pytest

from src.model import SpatialPrisonersDilemma
from src.simulation import run_simulation


@pytest.fixture
def grid():
    state = np.ones((11, 11), dtype=np.uint8)
    state[5, 5] = 0
    return state


def test_history_and_snapshots(grid):
    original = grid.copy()
    result = run_simulation(grid, 8, snapshot_generations=range(9))
    model = SpatialPrisonersDilemma(grid)
    np.testing.assert_array_equal(result.generations, np.arange(9))
    for t in range(9):
        previous = model.get_state()
        current = model.step() if t else previous
        snapshot = result.snapshots[t]
        assert snapshot.generation == t
        np.testing.assert_array_equal(snapshot.previous, previous)
        np.testing.assert_array_equal(snapshot.current, current)
        assert result.cooperation_history[t] == pytest.approx(current.mean())
    np.testing.assert_array_equal(grid, original)
    np.testing.assert_array_equal(result.final_grid, model.grid)


def test_zero_generations(grid):
    result = run_simulation(grid, 0, snapshot_generations=[0])
    np.testing.assert_array_equal(result.final_grid, grid)
    assert len(result.cooperation_history) == 1
    assert result.initial_cooperation == result.final_cooperation


def test_selected_snapshots(grid):
    result = run_simulation(grid, 8, snapshot_generations=[0,3,8])
    assert set(result.snapshots) == {0,3,8}
    assert not np.shares_memory(result.snapshots[0].current, grid)
    assert not np.shares_memory(result.snapshots[0].current, result.snapshots[0].previous)


def test_statistics(grid):
    result = run_simulation(grid, 8)
    values = result.cooperation_history[3:]
    assert result.mean_cooperation(3) == pytest.approx(values.mean())
    assert result.std_cooperation(3) == pytest.approx(values.std())
    assert result.summary(3)['transient'] == 3
    assert result.mean_cooperation(8) == result.final_cooperation
    assert result.std_cooperation(8) == 0
    for transient in [-1,9]:
        with pytest.raises(ValueError):
            result.mean_cooperation(transient)


def test_determinism_and_symmetry(grid):
    a = run_simulation(grid, 20)
    b = run_simulation(grid, 20)
    np.testing.assert_array_equal(a.cooperation_history, b.cooperation_history)
    np.testing.assert_array_equal(a.final_grid, b.final_grid)
    np.testing.assert_array_equal(a.final_grid, a.final_grid.T)
    np.testing.assert_array_equal(a.final_grid, np.flipud(a.final_grid))
    np.testing.assert_array_equal(a.final_grid, np.fliplr(a.final_grid))


def test_export(grid, tmp_path):
    result = run_simulation(grid, 8, snapshot_generations=[0,3,8])
    csv_path = tmp_path / 'data' / 'history.csv'
    npz_path = tmp_path / 'data' / 'states.npz'
    result.save_csv(csv_path)
    result.save_npz(npz_path)
    frame = pd.read_csv(csv_path)
    np.testing.assert_array_equal(frame['generation'], result.generations)
    np.testing.assert_allclose(frame['cooperation_fraction'], result.cooperation_history)
    with np.load(npz_path, allow_pickle=False) as data:
        np.testing.assert_array_equal(data['initial_grid'], grid)
        np.testing.assert_array_equal(data['final_grid'], result.final_grid)
        np.testing.assert_array_equal(data['generations'], result.generations)
        np.testing.assert_allclose(data['cooperation_history'], result.cooperation_history)
        assert data['b'].item() == result.b
        assert data['boundary'].item() == result.boundary
        for t, snapshot in result.snapshots.items():
            np.testing.assert_array_equal(data[f'current_{t}'], snapshot.current)
            np.testing.assert_array_equal(data[f'previous_{t}'], snapshot.previous)


@pytest.mark.parametrize('generations, snapshots, error', [
    (-1, None, ValueError), (1.5, None, TypeError),
    (5, [-1], ValueError), (5, [6], ValueError), (5, [1.5], TypeError),
])
def test_invalid_parameters(grid, generations, snapshots, error):
    with pytest.raises(error):
        run_simulation(grid, generations, snapshot_generations=snapshots)
