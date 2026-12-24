import math
import random


def sphere_function(x: list[float]) -> float:
    return sum(xi ** 2 for xi in x)


def _clamp(point: list[float], bounds: list[tuple[float, float]]) -> list[float]:
    return [max(low, min(high, val)) for val, (low, high) in zip(point, bounds)]


def _euclidean_distance(a: list[float], b: list[float]) -> float:
    return math.sqrt(sum((ai - bi) ** 2 for ai, bi in zip(a, b)))


def hill_climbing(
    func,
    bounds: list[tuple[float, float]],
    iterations: int = 1000,
    epsilon: float = 1e-6,
    step_size: float = 0.1,
    neighbors_count: int = 20,
):
    dim = len(bounds)
    current = [random.uniform(low, high) for low, high in bounds]
    current_value = func(current)

    for _ in range(iterations):
        best_neighbor = None
        best_neighbor_value = current_value

        for _ in range(neighbors_count):
            candidate = [
                xi + random.uniform(-step_size, step_size) for xi in current
            ]
            candidate = _clamp(candidate, bounds)
            candidate_value = func(candidate)

            if candidate_value < best_neighbor_value:
                best_neighbor = candidate
                best_neighbor_value = candidate_value

        if best_neighbor is None:
            break

        value_diff = abs(current_value - best_neighbor_value)
        pos_diff = _euclidean_distance(current, best_neighbor)

        current = best_neighbor
        current_value = best_neighbor_value

        if value_diff < epsilon or pos_diff < epsilon:
            break

    return current, current_value


def random_local_search(
    func,
    bounds: list[tuple[float, float]],
    iterations: int = 1000,
    epsilon: float = 1e-6,
    radius: float = 0.5,
):
    current = [random.uniform(low, high) for low, high in bounds]
    current_value = func(current)

    for _ in range(iterations):
        candidate = [
            xi + random.uniform(-radius, radius) for xi in current
        ]
        candidate = _clamp(candidate, bounds)
        candidate_value = func(candidate)

        if candidate_value < current_value:
            value_diff = abs(current_value - candidate_value)
            pos_diff = _euclidean_distance(current, candidate)

            current = candidate
            current_value = candidate_value

            if value_diff < epsilon or pos_diff < epsilon:
                break

    return current, current_value


def simulated_annealing(
    func,
    bounds: list[tuple[float, float]],
    iterations: int = 1000,
    temp: float = 1000.0,
    cooling_rate: float = 0.95,
    epsilon: float = 1e-6,
    step_size: float = 0.5,
):
    current = [random.uniform(low, high) for low, high in bounds]
    current_value = func(current)

    best = list(current)
    best_value = current_value

    current_temp = temp

    for _ in range(iterations):
        if current_temp < epsilon:
            break

        candidate = [
            xi + random.uniform(-step_size, step_size) for xi in current
        ]
        candidate = _clamp(candidate, bounds)
        candidate_value = func(candidate)

        delta = candidate_value - current_value

        accept = False
        if delta < 0:
            accept = True
        else:
            probability = math.exp(-delta / current_temp)
            if random.random() < probability:
                accept = True

        if accept:
            value_diff = abs(current_value - candidate_value)
            pos_diff = _euclidean_distance(current, candidate)

            current = candidate
            current_value = candidate_value

            if current_value < best_value:
                best = list(current)
                best_value = current_value

            if value_diff < epsilon and pos_diff < epsilon:
                break

        current_temp *= cooling_rate

    return best, best_value


if __name__ == "__main__":
    bounds = [(-5, 5), (-5, 5)]

    print("Hill Climbing:")
    hc_solution, hc_value = hill_climbing(sphere_function, bounds)
    print("Розв'язок:", hc_solution, "Значення:", hc_value)

    print("\nRandom Local Search:")
    rls_solution, rls_value = random_local_search(sphere_function, bounds)
    print("Розв'язок:", rls_solution, "Значення:", rls_value)

    print("\nSimulated Annealing:")
    sa_solution, sa_value = simulated_annealing(sphere_function, bounds)
    print("Розв'язок:", sa_solution, "Значення:", sa_value)
