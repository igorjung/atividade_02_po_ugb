from pulp import *

prob = LpProblem("Marcenaria", LpMaximize)

# Variáveis de Decisão
x1 = LpVariable("Mesas", 0, None, LpInteger)
x2 = LpVariable("Cadeiras", 0, None, LpInteger)

# Função Objetivo
prob += 50*x1 + 30*x2

# Restrições
prob += 5*x1 + 2*x2 <= 100 #Madeira
prob += 4*x1 + 2*x2 <= 60 #Tempo
prob += x1 + x2 <= 25 #Verniz
prob.solve(PULP_CBC_CMD(msg=False))

print("Lucro Máximo:", value(prob.objective))
print("Mesas:", x1.varValue)
print("Cadeiras:", x2.varValue)
print("Status da Solução:", LpStatus[prob.status])