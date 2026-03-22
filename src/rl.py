import numpy as np

class QPolicy:
    def __init__(self):
        self.Q = {}
        self.actions = [0, 50, 100, 150, 200]
        self.alpha = 0.1
        self.gamma = 0.95

    def state(self, inventory, risk):
        return (int(inventory/50), risk)

    def act(self, s):
        if s not in self.Q:
            self.Q[s] = np.zeros(len(self.actions))
        return self.actions[np.argmin(self.Q[s])]

    def update(self, s, a, cost, s2):
        ai = self.actions.index(a)
        self.Q[s][ai] += self.alpha * (
            cost + self.gamma * np.min(self.Q.get(s2, 0)) - self.Q[s][ai]
        )
