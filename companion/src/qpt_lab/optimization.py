"""Small continuous linear programs with explicit HiGHS acceptance checks."""

from collections.abc import Sequence
from dataclasses import asdict, dataclass
from math import isfinite


_STATUS = {
    0: "optimal",
    1: "limit",
    2: "infeasible",
    3: "unbounded",
    4: "solver_failure",
}


@dataclass(frozen=True)
class LinearProgramResult:
    status: str
    solver_status: int
    message: str
    tolerance: float
    decision_vector: tuple[float, ...] | None = None
    objective_value: float | None = None
    max_equality_residual: float | None = None
    max_inequality_violation: float | None = None
    max_bound_violation: float | None = None
    objective_discrepancy: float | None = None


def solve_linear_program(
    costs: Sequence[float],
    *,
    equality_matrix: Sequence[Sequence[float]] | None = None,
    equality_rhs: Sequence[float] | None = None,
    inequality_matrix: Sequence[Sequence[float]] | None = None,
    inequality_rhs: Sequence[float] | None = None,
    bounds: Sequence[tuple[float | None, float | None]] | None = None,
    tolerance: float = 1e-8,
) -> LinearProgramResult:
    """Minimize linear cost and check primal residuals and objective using absolute tolerance.

    The solver reports optimality. These checks audit feasibility and agreement
    with the reported objective in the supplied units. Scale the model when needed.
    """
    import numpy as np
    from scipy.optimize import linprog

    if not isfinite(tolerance) or tolerance <= 0:
        raise ValueError("tolerance must be finite and positive")
    costs = np.asarray(costs, dtype=float)
    if costs.ndim != 1 or not costs.size or not np.isfinite(costs).all():
        raise ValueError("costs must be a nonempty finite vector")

    def constraints(matrix, rhs, name):
        if matrix is None and rhs is None:
            return None, None
        if matrix is None or rhs is None:
            raise ValueError(f"{name} requires both matrix and right-hand side")
        matrix = np.asarray(matrix, dtype=float)
        rhs = np.asarray(rhs, dtype=float)
        if matrix.ndim != 2 or matrix.shape != (rhs.size, costs.size) or rhs.ndim != 1:
            raise ValueError(f"{name} dimensions do not match the decision vector")
        if not np.isfinite(matrix).all() or not np.isfinite(rhs).all():
            raise ValueError(f"{name} coefficients and right-hand side must be finite")
        return matrix, rhs

    equality_matrix, equality_rhs = constraints(equality_matrix, equality_rhs, "equalities")
    inequality_matrix, inequality_rhs = constraints(
        inequality_matrix, inequality_rhs, "inequalities"
    )
    bounds = [(0.0, None)] * costs.size if bounds is None else list(bounds)
    if len(bounds) != costs.size:
        raise ValueError("specify one bound pair per decision")
    for lower, upper in bounds:
        if any(value is not None and not isfinite(value) for value in (lower, upper)):
            raise ValueError("use None for an unbounded side")
        if lower is not None and upper is not None and lower > upper:
            raise ValueError("lower bound exceeds upper bound")

    solved = linprog(
        costs,
        A_ub=inequality_matrix,
        b_ub=inequality_rhs,
        A_eq=equality_matrix,
        b_eq=equality_rhs,
        bounds=bounds,
        method="highs",
    )
    status = _STATUS.get(solved.status, "solver_failure")
    if solved.status != 0:
        return LinearProgramResult(status, int(solved.status), str(solved.message), tolerance)

    verified = LinearProgramResult("invalid_solution", 0, str(solved.message), tolerance)
    if not solved.success or solved.x is None or solved.fun is None:
        return verified
    decision = np.asarray(solved.x, dtype=float)
    if decision.shape != costs.shape or not np.isfinite(decision).all() or not isfinite(solved.fun):
        return verified

    equality_residual = (
        float(np.max(np.abs(equality_matrix @ decision - equality_rhs), initial=0))
        if equality_matrix is not None else 0.0
    )
    inequality_violation = (
        float(np.max(inequality_matrix @ decision - inequality_rhs, initial=0))
        if inequality_matrix is not None else 0.0
    )
    bound_violation = 0.0
    for value, (lower, upper) in zip(decision, bounds, strict=True):
        if lower is not None:
            bound_violation = max(bound_violation, float(lower - value))
        if upper is not None:
            bound_violation = max(bound_violation, float(value - upper))
    objective = float(costs @ decision)
    discrepancy = abs(objective - float(solved.fun))
    if not all(map(isfinite, (equality_residual, inequality_violation, bound_violation, discrepancy))):
        return verified
    feasible = max(equality_residual, inequality_violation, bound_violation) <= tolerance
    matches_objective = discrepancy <= tolerance
    accepted = bool(feasible and matches_objective)
    return LinearProgramResult(
        status="optimal" if accepted else "invalid_solution",
        solver_status=0,
        message=str(solved.message),
        tolerance=tolerance,
        decision_vector=tuple(map(float, decision)) if accepted else None,
        objective_value=objective if accepted else None,
        max_equality_residual=equality_residual,
        max_inequality_violation=inequality_violation,
        max_bound_violation=bound_violation,
        objective_discrepancy=discrepancy,
    )


def calibration_optimization() -> dict:
    """Price a synthetic 1.5 MWh need with two offers limited to 1 MWh each."""
    costs = (40.0, 80.0)
    bounds = ((0.0, 1.0), (0.0, 1.0))
    coefficients = ((1.0, 1.0),)
    optimum = solve_linear_program(
        costs, equality_matrix=coefficients, equality_rhs=(1.5,), bounds=bounds
    )
    too_much_energy = solve_linear_program(
        costs, equality_matrix=coefficients, equality_rhs=(2.5,), bounds=bounds
    )
    if optimum.status != "optimal" or too_much_energy.status != "infeasible":
        raise RuntimeError(f"unexpected calibration statuses: {optimum.status}, {too_much_energy.status}")
    return {
        "data_basis": "synthetic",
        "solver": "scipy.optimize.linprog/highs",
        "decision_unit": "MWh",
        "objective_unit": "EUR",
        "price_eur_per_mwh": costs,
        "demand_mwh": 1.5,
        "offer_bounds_mwh": bounds,
        "optimum": asdict(optimum),
        "infeasible_demand_mwh": 2.5,
        "infeasible_probe": asdict(too_much_energy),
    }
