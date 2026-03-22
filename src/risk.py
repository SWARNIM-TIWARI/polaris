import numpy as np

def cvar(costs, alpha=0.95):
    tail = np.percentile(costs, alpha*100)
    return np.mean([c for c in costs if c >= tail])
