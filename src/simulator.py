import numpy as np

def simulate(env, policy, demand, risk_band, bayes):
    costs = []

    for d in demand:
        bayes.update(d)
        worst = bayes.worst_case()

        s = policy.state(env.inventory, risk_band)
        order = policy.act(s)

        inv, cost, _ = env.step(order, worst)
        s2 = policy.state(inv, risk_band)

        policy.update(s, order, cost, s2)
        costs.append(cost)

    return costs
