# Exercício Python 12
# Faça um algoritmo que leia o preço de um produto e mostre seu novo preço, com 5% de desconto.
#Testando uma ideia

print('Testando a entrada se realmente é numérico')
vlrprod = str(input('Informe o valor do produto: R$ '))
desconto = str(input('Informe o valor do desconto: R$ '))
# mesmo testando isdecimal ou isnumeric, o ponto ele não valida.
# if vlrprod.isdecimal() and desconto.isdecimal():
# OBS: tem que fazer antes um replace para remover o ponto e testar
if (vlrprod.replace('.','').isnumeric() and
        desconto.replace('.','').isnumeric()):
    print('Valor normal')
else:
    print('Erro - Valor não numérico!!!')
    exit()
vlrfinal = float(vlrprod) - (float(vlrprod) * float(desconto) / 100)
print('-' * 20)
print('Valor do produto: R$ {}'.format(vlrprod))
print('Desconto: {}%'.format(desconto))
print('Valor final: R$ {:.2f}'.format(vlrfinal))