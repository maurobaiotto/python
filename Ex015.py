# DESAFIO-015:
# Escreva um programa que pergunte a quantidade de Km percorridos por um carro alugado
# e a quantidade de dias pelos quais ele foi alugado.
# Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0,15 por Km rodado.
print('Cálculo de locadora - km x dias')
qtdeDias = int(input('Informe a quantidade de dias: '))
qtdeKm   = float(input('Informe a quantidade de km rodados km: '))
# pagar = qtde dias R$60 * kms rodados * 0.15
print(f'Total a pagar por {qtdeKm} km e por {qtdeDias} dias é de R${((qtdeKm * 0.15) + (qtdeDias * 60)):.2f}')
vlrDias = qtdeDias * 60
vlrKm   = qtdeKm   * 0.15
vlrTotal = vlrKm + vlrDias
print(f'Vlr dos Kms: {vlrKm:.2f}')
print(f'Vlr dos dias: {vlrDias:.2f}')
print(f'Total a pagar: R${vlrTotal:.2f}')
