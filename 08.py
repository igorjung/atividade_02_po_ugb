from pulp import *

prob = LpProblem("Eletronicos", LpMaximize)

x1 = LpVariable("Tablets", 0, None, LpInteger)
x2 = LpVariable("Smartphones", 0, None, LpInteger)

# função objetivo
prob += 100*x1 + 120*x2

# restrições corretas
prob += 4*x1 + 2*x2 <= 40 # Tempo de montagem
prob += x1 + 2*x2 <= 16 # Tempo de QA
prob += x2 <= 2*x1 # Porporção
prob += x1 + x2 >= 5 # Mínimo
prob += x1 + x2 <= 8 # Máximo
prob.solve(PULP_CBC_CMD(msg=False))

print("Lucro:", value(prob.objective))
print("Tablets:", value(x1))
print("Smartphones:", value(x2))
print("Status:", LpStatus[prob.status])
