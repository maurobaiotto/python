#DESAFIO-022
# Crie um programa que leia o nome completo de uma pessoa e mostre:
# O nome com todas as letras maiúsculas
# O nome com todas minúsculas.
# Quantas letras ao todo (sem considerar espaços).
# Qantas letras tem o primeiro nome.

nome = str(input('Digite seu nome: ')).strip()
#nome = 'Gustavo Guanabara'
print(nome)
print('O nome em maiúsculo - ' + nome.upper())
print('O nome em minúsculo - ' + nome.lower())
print('Total de caracteres: ' + str(len(nome)))
conta = (len(nome) - nome.count(' '))
print('Quantas letras, sem considerar os espaços: ' + str(conta))
print('Outra forma direta, quantas letras, sem os espaços: ' + str(len(nome.replace(' ', ''))))
print('Outra forma - Seu nome tem {} letras'.format(nome.find(' ')))
primeiro = (nome.split()[0].strip())
print(f'Seu nome é {primeiro}.')
print('Total de letras no primeiro nome: ' + str(len(primeiro)))






