import numpy as np

class InventoryEnv:
    def __init__(self, init_inventory=300):
        self.inventory = init_inventory

    def step(self, order, demand):
        self.inventory += order
        self.inventory -= demand

        stockout = max(0, -self.inventory)
        self.inventory = max(0, self.inventory)

        cost = self.inventory * 1 + stockout * 5
        return self.inventory, cost, stockout
