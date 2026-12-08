# Desafio-010
# Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos
# Dólares ela pode comprar.
# Considere USS1.00 = R$3.27

print('Converter reais para dólares - cotação 3.27')
vlreal = float(input('Informe o valor para conversão em R$: '))
print(f'A conversão de R${vlreal:.2f} é U$${vlreal / 3.27:.2f}.')
