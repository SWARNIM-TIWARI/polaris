import numpy as np

def human_policy(inventory):
    return 200 if inventory < 120 else 0


def ai_policy(inventory, demand_history, risk_band):
    mean = np.mean(demand_history)
    std = np.std(demand_history)

    if risk_band == "high":
        safety = 2.0 * std
    elif risk_band == "low":
        safety = 1.0 * std
    else:
        safety = 1.5 * std

    reorder_point = mean * 5 + safety

    return max(0, int(reorder_point - inventory))
