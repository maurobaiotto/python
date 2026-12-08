# Verificar se é par ou impar
print('Digite uma faixa de valores para identificar PAR/IMPAR.')
num1 = int(input('Inicio: '))
num2 = int(input('Fim: '))
if num1 > num2:
    print(f'Primeiro valor {num1} tem que ser menor que o segundo valor {num2}')
    exit()
print("Continuando!!!")
contador = num1
while contador <= num2:
    if contador % 2 == 0:
       print(f'{contador} - PAR')
       contador += 1
    else:
       print(f'{contador} - IMPAR')
       contador += 1
print('FIM')
