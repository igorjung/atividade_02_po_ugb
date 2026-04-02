from pulp import *

prob = LpProblem("Brinquedos", LpMaximize)

# Variáveis de Decisão
x1 = LpVariable("Carrinhos", 0, None, LpInteger)
x2 = LpVariable("Bonecas", 0, None, LpInteger)

# Função Objetivo
prob += 12*x1 + 10*x2 

# Objetivo e Restrições
prob += 3*x1 + 2*x2 <= 60 #Plástico
prob += 2*x1 + 1*x2 <= 40 #Tempo
prob += 1*x1 + 1*x2 <= 30 #Tempo de pintura

prob.solve(PULP_CBC_CMD(msg=False))
print("Lucro:", value(prob.objective))
print("Carrinhos:", x1.varValue)
print("Bonecas:", x2.varValue)
print("Status da Solução:", LpStatus[prob.status])