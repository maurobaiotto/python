#DESAFIO-024
#Crie um programa que leia o nome de uma cidade e diga se ela começa ou não com o nome 'SANTO'
cidade = str(input('Qual o nome da cidade? ')).strip()
if cidade[0:5].upper() == 'SANTO':
    #cidade[:5]
    print(f'Verdadeiro: A cidade {cidade} começa com SANTO')
else:
    print(f'Falso: A cidade de {cidade} não começa com SANTO')

# outra forma

nome = str(input('Informe o nome de uma cidade: ')).strip().upper()
print(f'Resposta: {nome.startswith('SANTO')}')
# OU
print(nome[:5] == 'SANTO')


