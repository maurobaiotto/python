# DESAFIO-028
# Escreva um programa que faça o computador "pensar" em um numero inteiro
# entre 0 e 5 e peça para o usuário tentar dascobrir qual foi o número escolhido pelo
# computador. O programa deve escrever na tela se o usuário venceu ou perdeu.

import random

print('---DESAFIO 028 - Programa Número Aleatorio---')
print('Tentando adivinhar o número aleatório!!!')
num1 = random.randint(0, 5)
num2 = int(input('Informe um número de 0 a 5: '))
if num1 == num2:
    print(f'VENCEU!!! Aleatório: {num1} - Seu número: {num2}')
else:
    print(f'PERDEU!!! Aleatório: {num1} - Seu número: {num2}')

print('Resultado:', f'VENCEU!!! {num1} igual a {num2}' if num1 == num2 else f'PERDEU!!! {num1} diferente de {num2}')
print('---Fim do programa  - Numero Aleatórico---')