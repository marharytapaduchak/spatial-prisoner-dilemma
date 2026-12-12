"""Core spatial prisoner's dilemma model."""

import numpy as np
from scipy.ndimage import convolve, maximum_filter


COOPERATOR = 1
DEFECTOR = 0

MOORE_KERNEL = np.ones((3, 3), dtype=np.int32)


class SpatialPrisonersDilemma:
    """Deterministic spatial evolutionary game model."""

    def __init__(
        self,
        grid: np.ndarray,
        b: float = 1.9,
        self_interaction: bool = True,
        boundary: str = "fixed",
    ):
        """Initialize the model with a given spatial configuration."""
        grid = np.asarray(grid)

        if grid.ndim != 2 or grid.size == 0:
            raise ValueError("The grid must be a non-empty 2D array.")

        if not np.all(np.isin(grid, [DEFECTOR, COOPERATOR])):
            raise ValueError("The grid must contain only 0 and 1.")

        if not np.isfinite(b) or b <= 1:
            raise ValueError("The temptation parameter b must exceed 1.")

        if boundary not in ("fixed", "periodic"):
            raise ValueError("Unsupported boundary condition.")

        self.grid = grid.astype(np.uint8, copy=True)
        self.b = float(b)
        self.self_interaction = self_interaction
        self.boundary = boundary
        self.generation = 0

        self.kernel = MOORE_KERNEL.copy()

        if not self.self_interaction:
            self.kernel[1, 1] = 0

        self.mode = (
            "constant" if boundary == "fixed" else "wrap"
        )

    @property
    def shape(self) -> tuple[int, int]:
        """Return the lattice dimensions."""
        return self.grid.shape

    @property
    def cooperation_fraction(self) -> float:
        """Return the current fraction of cooperators."""
        return float(np.mean(self.grid))

    def count_cooperators(self) -> np.ndarray:
        """Count cooperators in each local neighborhood."""
        return convolve(
            self.grid.astype(np.int32),
            self.kernel,
            mode=self.mode,
            cval=0,
        )

    def calculate_payoffs(self) -> np.ndarray:
        """Calculate the total payoff of every agent."""
        cooperator_counts = self.count_cooperators()

        return np.where(
            self.grid == COOPERATOR,
            cooperator_counts,
            self.b * cooperator_counts,
        )

    def update_strategies(
        self,
        payoffs: np.ndarray,
    ) -> np.ndarray:
        """Determine the next strategies synchronously."""

        cooperator_payoffs = np.where(
            self.grid == COOPERATOR,
            payoffs,
            -np.inf,
        )

        defector_payoffs = np.where(
            self.grid == DEFECTOR,
            payoffs,
            -np.inf,
        )

        best_cooperator = maximum_filter(
            cooperator_payoffs,
            size=3,
            mode=self.mode,
            cval=-np.inf,
        )

        best_defector = maximum_filter(
            defector_payoffs,
            size=3,
            mode=self.mode,
            cval=-np.inf,
        )

        next_grid = self.grid.copy()

        next_grid[best_cooperator > best_defector] = COOPERATOR
        next_grid[best_defector > best_cooperator] = DEFECTOR

        # Preserve the current strategy in case of a tie.
        return next_grid

    def step(self) -> np.ndarray:
        """Advance the model by one generation."""
        payoffs = self.calculate_payoffs()

        self.grid = self.update_strategies(payoffs)
        self.generation += 1

        return self.grid.copy()

    def get_state(self) -> np.ndarray:
        """Return an independent copy of the current lattice."""
        return self.grid.copy()

    def reset(self, grid: np.ndarray) -> None:
        """Reset the model to a new initial configuration."""
        self.__init__(
            grid=grid,
            b=self.b,
            self_interaction=self.self_interaction,
            boundary=self.boundary,
        )
    