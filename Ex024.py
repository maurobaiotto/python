#DESAFIO-024
#Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome 'SANTO'
cidade = str(input('Qual o nome da cidade? '))
if cidade[0:5].upper() == 'SANTO':
    print(f'A cidade {cidade} começa com SANTO')
else:
    print(f'A cidade de {cidade} não começa com SANTO')

