from pulp import *

prob = LpProblem("Moveis", LpMaximize)

x1 = LpVariable("Armarios", 0, None, LpInteger)
x2 = LpVariable("Estantes", 0, None, LpInteger)
x3 = LpVariable("Gaveteiros", 0, None, LpInteger)

# função objetivo
prob += 150*x1 + 100*x2 + 80*x3

# restrições corretas
prob += 10*x1 + 5*x2 + 4*x3 <= 200 # MDF
prob += 6*x1 + 3*x2 + 2*x3 <= 120 # Tempo
prob += x1 >= 5 # Minímo de armários
prob += x2 >= 5 # Minímo de estantes
prob += x3 >= 5 # Minímo de gaveteiro
prob += x1 <= 15 # Máximo de armários
prob += x2 + x3 <= 30 # Máximo de estante e gaveteiro
prob.solve(PULP_CBC_CMD(msg=False))

print("Lucro:", value(prob.objective))
print("Armarios:", value(x1))
print("Estantes:", value(x2))
print("Gaveteiros:", value(x3))
print("Status:", LpStatus[prob.status])
