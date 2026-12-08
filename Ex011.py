# DESAFIO-011
# Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua árca e
# a quantidade de tinta necessária para pintá-la, sabendo que cada litro de tinta, pinta uma área de 2m2.

print('Cálculo da quantidade de tinta na obra')

larg = float(input('Informe a largura (metros): '))
alt = float(input('Informe a altura (metros): '))
area = larg * alt
# 1 litro pinta 2m2
litro = area / 2

print(f'Para pintar uma área de {area:.2f}, será necessário {litro:.2f} litros de tinta.')
