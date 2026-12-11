# DESAFIO-018
# Faça um programa que leia o ângulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse ângulo
import math

angulo = float(input('Digite o angulo: '))
radiano = math.radians(angulo)
print(f'Angulo: {angulo}')
print(f'Seno: {math.asin(radiano):.4f}')
print(f'Cosseno: {math.cos(radiano):.4f}')
print(f'Tangente: {math.tan(radiano):.4f}')




