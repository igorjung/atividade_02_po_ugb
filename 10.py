from pulp import *

prob = LpProblem("Ração", LpMaximize)

# Variáveis de Decisão
x1 = LpVariable("Milho", 0, None, LpInteger)
x2 = LpVariable("Soja", 0, None, LpInteger)
x3 = LpVariable("Suplemento", 0, None, LpInteger)

# Função Objetivo
prob += 2*x1 + 5*x2 + 12*x3 

# Objetivo e Restrições
prob += 5*x1 + 20*x2 + 10*x3 >= 400 #Proteína
prob += 30*x1 + 10*x2 + 5*x3 >= 600 #Caloria
prob += 1*x1 + 1*x2 + 1*x3 <= 100 #Máximo geral
prob += 1*x3 <= 10 #Máximo de Suplemento
prob += 1*x1 >= 50 #Mínimo de Milho
prob.solve(PULP_CBC_CMD(msg=False))

print("Lucro:", value(prob.objective))
print("Milho:", x1.varValue)
print("Soja:", x2.varValue)
print("Suplemento:", x3.varValue)
print("Status da Solução:", LpStatus[prob.status])