import numpy as np

def learn_risk_band(demand_history):
    """
    Predict volatility risk band.
    Cold-start safe.
    """

    # Cold start: not enough data
    if len(demand_history) < 7:
        return "medium"  # conservative default

    volatility = np.std(demand_history)

    if volatility > 25:
        return "high"
    elif volatility < 15:
        return "low"
    return "medium"
