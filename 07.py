from pulp import *

prob = LpProblem("Uniformes", LpMaximize)

x1 = LpVariable('Futebol', 0, None, LpInteger)
x2 = LpVariable('Basquete', 0, None, LpInteger)

# função objetivo
prob += 40*x1 + 30*x2

# restrições corretas
prob += 3*x1 + 2*x2 <= 30 # Corte
prob += 2*x1 + 3*x2 <= 24 # Costura
prob += x1 >= 2 # Mínimo futebol
prob += x2 <= 6 # Máximo basquete
prob += x1 + x2 <= 10 # Limite total
prob.solve(PULP_CBC_CMD(msg=False))

print("Lucro:", value(prob.objective))
print("Futebol:", value(x1))
print("Basquete:", value(x2))
print("Status da Solução:", LpStatus[prob.status])