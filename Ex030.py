# DESAFIO-030
# Crie um programa que leia um número e mostre na tela se ele é par ou impar

print('DESAFIO 030 - Número PAR ou IMPAR')
num = int(input('Informe um número: '))
if num % 2 == 0:
    print(f'Número {num} = PAR')
else:
    print(f'Número {num} = IMPAR')
print(f'RESULTADO: numero {num} é','PAR' if num % 2 == 0 else 'IMPAR')

print('FIM DESAFIO 030')