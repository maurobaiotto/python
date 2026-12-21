#DESAFIO-025
#Crie um programa que leia o nome de uma pessoa e diga se ela tem 'SILVA' no nome
nome1 = str(input('Digite o nome da pessoa: ')).strip()
print(f'Seu nome tem silva? {'silva' in nome1.lower()}')


# Outra forma com if

nome = input('Digite seu nome: ')
quebra = nome.upper().split()
#total = quebra.count('SILVA')
if (quebra.count('SILVA')) == 0:
    print(f'O nome informado: {nome}, não contém a palavra SILVA!')
else:
    print(f'O nome informado: {nome}, contém a palavra SILVA!')
