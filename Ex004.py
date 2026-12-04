# Desafio 004 - Faça um programa que leia algo pelo teclado e mostre na tela seu tipo primitivo e todas
#               as informações possíveis sobre ele

print('Desafio 004 - Informe algo para discriminar')
var = input('Digite algo: ')
print('Tipo primitivo desse valor é', type(var))
print('É apenas espaços? ', var.isspace())
print('É numérico? ', var.isnumeric())
print('É alfabético? ', var.isalpha())
print('É alfanumérico? ', var.isalnum())
print('Está em maiúsculas? ', var.isupper())
print('Está em minúsculas? ', var.islower())
print('Está capitalizada? ', var.istitle())
# The istitle() method returns True if all words in a text start with a upper case letter,
# AND the rest of the word are lower case letters, otherwise False.


