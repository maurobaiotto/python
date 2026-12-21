#DESAFIO-027
# Faça um programa que leia o nome completo de uma pessoa, mostrando em
# seguida o primeiro e o último nome separadamente.
#
# Ex: Ana Maria de Souza
# primeiro = Ana
# último = Souza
nome = str(input('Digite seu nome completo: ')).strip()
print(f'Nome: {nome.split()[0]}')
print(len(nome.split()))
print(f'Sobrenome: {nome.split()[len(nome.split())-1]}')
# OU
print(f'O nome informado é {nome.split()[0]}')
print(f'O sobrenome informado é {nome.split()[nome.count(' ')]}')
