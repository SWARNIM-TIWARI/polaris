import numpy as np
import pandas as pd
import duckdb

from env import InventoryEnv
from bayes import BayesianDemand
from simulator import simulate
from rl import QPolicy
from risk import cvar

# -------------------------
# DATABASE
# -------------------------
con = duckdb.connect("data/polaris.duckdb")

con.execute("""
CREATE TABLE IF NOT EXISTS runs (
    run_id INTEGER,
    policy TEXT,
    scenario TEXT,
    avg_cost DOUBLE,
    cvar DOUBLE,
    regret DOUBLE
)
""")

con.execute("""
CREATE TABLE IF NOT EXISTS daily_metrics (
    run_id INTEGER,
    day INTEGER,
    inventory DOUBLE,
    cost DOUBLE,
    stockout DOUBLE
)
""")

con.execute("""
CREATE TABLE IF NOT EXISTS policies (
    policy TEXT,
    description TEXT,
    risk_posture TEXT
)
""")

# Reset tables (safe for research)
con.execute("DELETE FROM runs")
con.execute("DELETE FROM daily_metrics")
con.execute("DELETE FROM policies")

# -------------------------
# REGISTER POLICIES
# -------------------------
policy_registry = [
    ("Heuristic", "Fixed reorder threshold", "medium"),
    ("Conservative", "Overstock to avoid stockouts", "low"),
    ("RL_Constrained", "Learns under constraints", "adaptive")
]

con.executemany("INSERT INTO policies VALUES (?, ?, ?)", policy_registry)

# -------------------------
# SCENARIOS
# -------------------------
scenarios = {
    "baseline": (100, 20),
    "high_volatility": (100, 35)
}

run_id = 1

for scenario, (mu, sigma) in scenarios.items():
    demand = np.random.normal(mu, sigma, 365)

    # -------- Heuristic Policy --------
    env = InventoryEnv()
    bayes = BayesianDemand()
    costs = []

    for day, d in enumerate(demand):
        order = 200 if env.inventory < 120 else 0
        bayes.update(d)
        inv, cost, stockout = env.step(order, d)

        costs.append(cost)

        con.execute(
            "INSERT INTO daily_metrics VALUES (?, ?, ?, ?, ?)",
            (run_id, day, inv, cost, stockout)
        )

    con.execute(
        "INSERT INTO runs VALUES (?, ?, ?, ?, ?, ?)",
        (run_id, "Heuristic", scenario, np.mean(costs), cvar(costs), np.mean(costs) - 90)
    )
    run_id += 1

    # -------- RL Policy --------
    env = InventoryEnv()
    policy = QPolicy()
    bayes = BayesianDemand()

    costs = simulate(env, policy, demand, "medium", bayes)

    for day, cost in enumerate(costs):
        con.execute(
            "INSERT INTO daily_metrics VALUES (?, ?, ?, ?, ?)",
            (run_id, day, env.inventory, cost, 0)
        )

    con.execute(
        "INSERT INTO runs VALUES (?, ?, ?, ?, ?, ?)",
        (run_id, "RL_Constrained", scenario, np.mean(costs), cvar(costs), np.mean(costs) - 90)
    )

    run_id += 1

print("POLARIS: All scenarios and policies executed & stored.")
