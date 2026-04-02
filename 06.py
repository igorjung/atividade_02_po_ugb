from pulp import *

prob = LpProblem("Tinta", LpMaximize)

# Variáveis de Decisão
x1 = LpVariable("Fachada", 0, None, LpContinuous)
x2 = LpVariable("Interior", 0, None, LpContinuous)

# Função Objetivo
prob += 10*x1 + 8*x2

# Restrições
prob += 6*x1 + 4*x2 <= 24  # M1
prob += 1*x1 + 2*x2 <= 6  # M2
prob += 1*x1 + 2*x2 <= 5  # Demanda
prob.solve(PULP_CBC_CMD(msg=False))

print("Lucro:", value(prob.objective))
print("Fachada:", x1.varValue)
print("Interior:", x2.varValue)
print("Status da Solução:", LpStatus[prob.status])