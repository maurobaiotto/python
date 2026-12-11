# DESAFIO-017
# Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triângulo
# retangulo, calcule e mostre o comprimento da hipotenusa.
import math

catop = float(input('Comprimento do cateto oposto: '))
catadd = float(input('Comprimento do cateto adjacente: '))

print(f'A hipotenusa vai medir: {math.hypot(catop, catadd):.2f}')