import numpy as np

class BayesianDemand:
    def __init__(self, mu0=100, sigma0=20):
        self.mu = mu0
        self.sigma = sigma0

    def update(self, obs):
        self.mu = 0.9 * self.mu + 0.1 * obs
        self.sigma = max(5, 0.9 * self.sigma)

    def worst_case(self, z=1.65):
        return self.mu + z * self.sigma
