# DESAFIO-007
# Desenvolva um programa que leia as duas notas de um aluno, calcule e mostre a sua média

num1 = float(input('Informe a 1º nota: '))
num2 = float(input('Informe a 2º nota: '))
media = (num1 + num2) / 2
print(f'Média das notas {num1} e {num2} é {(num1 + num2) / 2:.1f}.')
print('Media das notas {:.1f} e {:.1f} é igual a {:.1f}'.format(num1, num2, media))