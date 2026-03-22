class DecisionGovernor:
    def __init__(
        self,
        service_level_min=0.95,
        service_level_max=0.98,
        max_daily_cost=500,
        risk_appetite="medium"
    ):
        self.service_level_min = service_level_min
        self.service_level_max = service_level_max
        self.max_daily_cost = max_daily_cost
        self.risk_appetite = risk_appetite

    def approve(self, proposed_order, estimated_cost):
        if estimated_cost > self.max_daily_cost:
            return int(proposed_order * 0.5)  # throttle
        return proposed_order
