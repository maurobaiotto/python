# Desafio 004 - Faça um programa que leia algo pelo teclado e mostre na tela seu tipo primitivo e todas
#               as informações possíveis sobre ele


var = input('Digite algo: ')
print(type(var))
print('É numérico? ', var.isnumeric())
print('É alfanumérico? ', var.isalpha())
print('É lower? ', var.islower())
print('É upper? ', var.isupper())
