# DESAFIO 030
# Desenvolva um programa que pergunte a  distância  de uma viagem em km.
# Calcule o preço da passagem, cobrando
# 0.50 por km para viagens de até 200 km ou
# 0.45 para viagens mais longas
print('DESAFIO 031 - Cálculo da passagem')
dist = float(input('Qual a distância da viagem em km? '))
if dist <= 200:
    vlr = dist * 0.50
    print(f'O valor da passagem será de {vlr:.2f} reais ({dist:.2f} * 0.50)')
else:
    vlr = dist * 0.45
    print(f'O valor da passagem será de {vlr:.2f} reais ({dist:.2f} * 0.45)')
print('FIM do programa - DESAFIO 031')