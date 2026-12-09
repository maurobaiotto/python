# Desafio-012
# Faça um algoritmo que leia o preço de um # produto e mostre seu
# novo preço, com 5% de  desconto.
# OBS: Troquei de fixo para que informe o desconto)

print('Calculo do desconto')
var = float(input('Informe o valor do produto: R$'))
d = float(input('Informe o desconto(%): '))
b = var * (d / 100)
print(f'Valor normal: {var:.2f}')
print(f'Total desconto: {b:.2f} ')
print(f'Valor final - {d}%: {var - b:.2f}')
print(f'Valor final - {d}%: {var - (var * d / 100):.2f}')
