# DESAFIO-017
# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo
# retangulo, calcule e mostre o comprimento da hipotenusa.
from math import hypot

catop = float(input('Comprimento do cateto oposto: '))
catadd = float(input('Comprimento do cateto adjacente: '))
hipote = ((catop ** 2 + catadd ** 2) ** (1/2))
print(f'A hipotenusa vai medir: {hipote:.2f}')
print(f'A hipotenusa vai medir: {hypot(catop, catadd):.2f}')
