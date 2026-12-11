# DESAFIO-018
# Faça um programa que leia o ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo
from math import radians, sin, cos, tan

angulo = float(input('Digite o ângulo: '))
radiano = radians(angulo)
print(f'Para o Angulo de {angulo}º:')
print(f'Seno: {sin(radiano):.2f}')
print(f'Cosseno: {cos(radiano):.2f}')
print(f'Tangente: {tan(radiano):.2f}')




