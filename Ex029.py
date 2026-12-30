# DESAFIO-029
# Escreva um programa que leia a velocidade de um carro
# Se ele ultrapassar 80 km/h, mostre uma mensagem dizendo que ele foi multado
# A multa vai custar R$ 7,00 por cada km acima do limite
print('DESAFIO-029')
print('Programa cálculo da velocidade de um carro')

velocidade = int(input('Qual a velocidade do carro? '))
if velocidade >= 80:
    excesso = velocidade - 80
    multa = excesso * 7
    print(f'Alta Velocidade - {velocidade} - excedeu: {excesso}KM/h Multa (R$ 7/KMh acima do limite): R$ {multa:.2f} ')
else:
    print(f'Velocidade permitida: {velocidade} KM')
print('FIM do Programa - DESAFIO 029')
