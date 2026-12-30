# DESAFIO-032
# Faça um programa que leia um ano qualquer e mostre se ele é bissexto
#Existem três regras:
#1. O ano precisa ser divisível por 4.
#2. Se for divisível por 100, não é bissexto.
#3. Porém, se também for divisível por 400, é bissexto.

print('DESAFIO 032 - ANO BISSEXTO (possui 366 dias)')
ano = int(input('Que ano deseja analisar? '))
if ano % 400 == 0 or ano % 4 == 0 and ano % 100 != 0:
    print('Ano bissexto')
else:
    print('Não é Ano bissexto')
print('FIM DESAFIO 032')
