import numpy as np

class ChaosEngine:
    def __init__(self, shock_probability=0.05):
        self.shock_probability = shock_probability

    def apply(self, base_demand, day):
        demand = base_demand

        chaos_event = None

        # Demand spike
        if np.random.rand() < self.shock_probability:
            spike = np.random.uniform(1.3, 1.7)
            demand *= spike
            chaos_event = "DEMAND_SPIKE"

        # Black swan week
        if 120 < day < 130:
            demand *= 1.8
            chaos_event = "BLACK_SWAN"

        return demand, chaos_event
