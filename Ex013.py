# Desafio 013
# Faça um algoritmo que leia o salário de um funcionário e mostre seu novo salário, com
# 15% de aumento.

print('Cálculo do salário + 15%')
sal = float(input('Informe o salário: R$ '))
per = 15
var = sal + (sal * per / 100)
print(f'Salario atual: {sal:.2f} - Percentual de aumento: {per}% - Salario final: {var:.2f}')
