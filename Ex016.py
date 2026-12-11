# DESAFIO-016
# Crie um programa que leia um numero Real qualquer pelo teclado e mostre na tela a sua porção Inteira.
# Ex:
# Digite um número: 6.127
# 0 número 6.127 tem a parte Inteira 6.
from math import trunc

num = float(input('Informe um número qualquer: '))
print(f'Para o número {num}, a porção inteira é {trunc(num)}')
print(f'Para o número {num}, a porção inteira é {int(num)}')
