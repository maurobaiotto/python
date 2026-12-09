# Desafio-010
# Crie um programa que leia quanto dinheiro uma pessoa tem na carteira e mostre quantos
# Dólares ela pode comprar considere USS1.00 = R$3.27

print('Converter reais para DólaresUS$ e Euros')
vlreal = float(input('Informe o valor para conversão em R$: '))
cDolar = float(input('Informe a cotação US$: '))
cEuro = float(input('Informe o valor do Euro: '))
print(f'A conversão de R${vlreal:.2f} para Dolar é US${vlreal / cDolar:.2f}.')
print(f'A conversão de R${vlreal:.2f} para Euro é €{vlreal / cEuro:.2f}.')
print('Com R${:.2f} você pode comprar US${:.2f} ou €{:.2f}'.format(vlreal, vlreal / cDolar, vlreal / cEuro))
