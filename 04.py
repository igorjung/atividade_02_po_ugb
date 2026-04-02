from pulp import *

prob = LpProblem("Bicicletas", LpMaximize)

# Variáveis de Decisão
x1 = LpVariable("Montanha", 0, None, LpContinuous)
x2 = LpVariable("Passeio", 0, None, LpContinuous)

# Função Objetivo
prob += 80*x1 + 60*x2

# Restrições
prob += 2*x1 + 1*x2 <= 20  # Kit de engrenagen
prob += 3*x1 + 3*x2 <= 45  # Tempo de montagem
prob += 1*x1 + 1*x2 <= 12  # Espaço
prob.solve(PULP_CBC_CMD(msg=False))

print("Lucro:", value(prob.objective))
print("Montanha:", x1.varValue)
print("Passeio:", x2.varValue)
print("Status da Solução:", LpStatus[prob.status])