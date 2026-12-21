#DESAFIO-026
#Faça um programa que leia uma frase pelo teclado e mostre:
#Quantas vezes aparece a palavra "A"
#Em que posição ela aparece a primeira vez
#Em que posição ela aparece a última vez
from itertools import count
#frase = 'Eu sou a lenda!!!'.upper()
frase = str(input('Digite uma frase: ')).strip().upper()
print(f'A letra A, aparece ' + str(frase.count('A')) + ' vezes')
conta1 = frase.find('A') + 1
conta2 = frase.rfind('A') + 1
print(f'A letra A aparece na frase a primeira vez na posição {str(conta1)}')
print(f'A letra A aparece na frase a última vez na posição {str(conta2)}')


