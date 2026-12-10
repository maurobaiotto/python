# calcular no preco do produto a vista 10% a menos e parcelado 8% a mais

print('Cálculo do valor final do produto')
vlrProd = float(input('Informe o valor do produto: R$ '))
print(f'Valor do produto a vista (-10%) {vlrProd - (vlrProd * 10 / 100):.2f}')
print(f'Valor do produto a prazo (+8%) {vlrProd + (vlrProd * 8 / 100):.2f}')
