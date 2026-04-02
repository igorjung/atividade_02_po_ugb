from pulp import *

prob = LpProblem("Suco", LpMaximize)

# Variáveis de Decisão
x1 = LpVariable("Laranja", 0, None, LpContinuous)
x2 = LpVariable("Melancia", 0, None, LpContinuous)

# Função Objetivo
prob += 8*x1 + 6*x2

# Restrições
prob += 10*x1 + 2*x2 <= 100  # Frutas
prob += 5*x1 + 10*x2 <= 120  # Minutos
prob += 1*x1 + 1*x2 <= 20  # Armazenamento
prob.solve(PULP_CBC_CMD(msg=False))

print("Lucro:", value(prob.objective))
print("Laranja:", x1.varValue)
print("Melancia:", x2.varValue)
print("Status da Solução:", LpStatus[prob.status])