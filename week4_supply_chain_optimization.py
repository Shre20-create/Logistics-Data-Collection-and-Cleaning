"""
Week 4: Supply Chain Network Optimization
Scenario: Ship products from 3 plants to 4 distribution centres.
Solver: SciPy linprog (linear programming).
Run: python week4_supply_chain_optimization.py
"""
import numpy as np
from scipy.optimize import linprog

plants = ["Plant A", "Plant B", "Plant C"]
dcs = ["North DC", "South DC", "East DC", "West DC"]

# Maximum plant supply (units)
supply = np.array([500, 400, 600], dtype=float)

# Required demand at each distribution centre (units)
demand = np.array([300, 350, 400, 250], dtype=float)

# Unit shipping cost in illustrative cost units per unit shipped
cost = np.array([
    [4, 6, 9, 7],  # Plant A -> each DC
    [5, 4, 7, 6],  # Plant B -> each DC
    [8, 7, 3, 5],  # Plant C -> each DC
], dtype=float)

# Transit time in days for each plant-DC lane
transit_days = np.array([
    [2, 4, 5, 3],
    [3, 2, 4, 4],
    [5, 4, 2, 3],
], dtype=float)

# Maximum units allowed on each route (lane capacity)
lane_capacity = np.array([
    [300, 250, 250, 200],
    [250, 300, 250, 200],
    [200, 250, 350, 250],
], dtype=float)

def optimize_network(plant_capacity, max_average_days=4.0):
    n_plants, n_dcs = cost.shape

    # Decision variables x[i,j] are units shipped from plant i to DC j.
    # Flattened variable order is row-major: A-North, A-South, ...
    A_eq, b_eq = [], []

    # Meet each DC's demand exactly.
    for j in range(n_dcs):
        row = np.zeros((n_plants, n_dcs))
        row[:, j] = 1
        A_eq.append(row.ravel())
        b_eq.append(demand[j])

    A_ub, b_ub = [], []

    # Do not exceed each plant's available supply.
    for i in range(n_plants):
        row = np.zeros((n_plants, n_dcs))
        row[i, :] = 1
        A_ub.append(row.ravel())
        b_ub.append(plant_capacity[i])

    # Do not exceed route/lane capacity.
    for i in range(n_plants):
        for j in range(n_dcs):
            row = np.zeros((n_plants, n_dcs))
            row[i, j] = 1
            A_ub.append(row.ravel())
            b_ub.append(lane_capacity[i, j])

    # Weighted average transit time must not exceed the service limit.
    # Linear form: sum(transit_days[i,j] * x[i,j]) <= limit * total demand.
    A_ub.append(transit_days.ravel())
    b_ub.append(max_average_days * demand.sum())

    result = linprog(
        c=cost.ravel(),
        A_ub=np.array(A_ub), b_ub=np.array(b_ub),
        A_eq=np.array(A_eq), b_eq=np.array(b_eq),
        bounds=(0, None), method="highs"
    )

    if not result.success:
        raise RuntimeError(f"Optimization failed: {result.message}")

    shipment = result.x.reshape(n_plants, n_dcs)
    weighted_days = float((transit_days * shipment).sum())
    average_days = weighted_days / demand.sum()

    print("\\nOptimal shipment plan (units):")
    for i, plant in enumerate(plants):
        for j, dc in enumerate(dcs):
            if shipment[i, j] > 1e-6:
                print(f"{plant} -> {dc}: {shipment[i,j]:.0f}")

    print(f"Total shipping cost: {result.fun:.2f}")
    print(f"Average transit time: {average_days:.2f} days")
    print(f"Average cost per unit: {result.fun / demand.sum():.2f}")
    return result, shipment

if __name__ == "__main__":
    print("BASE CASE")
    base_result, base_shipments = optimize_network(supply, max_average_days=4.0)

    # Disruption scenario: Plant B has a temporary capacity reduction.
    print("\\nDISRUPTION CASE: Plant B capacity falls from 400 to 250 units")
    reduced_supply = np.array([500, 250, 600], dtype=float)
    disruption_result, disruption_shipments = optimize_network(
        reduced_supply, max_average_days=4.0
    )

    print("\\nCost increase due to disruption:",
          disruption_result.fun - base_result.fun)
