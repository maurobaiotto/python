# Escreva um programa que converta uma temperatura digitando em graus Celsius e converta para graus Fahrenheit.

print('Conversor de temperatura - Celsius para fahrenheit')
saida = ' '
while saida.upper() != 'S':
   temp = float(input('Informe a temperatura em ºC: '))
   print(f'A temperatura de {temp}ºC é {(temp * 1.8) + 32:.1f}ºF')
   print(f'A temperatura de {temp}ºC é {temp * 1.8 + 32:.1f}ºF')
   print(f'A temperatura de {temp}ºC é {(9 * temp / 5) + 32:.1f}ºF')
   # não precisa os parenteses, porque segue a ordem de precedência
   # uso para ficar mais explicito
   saida = str(input('Digite (S/s) para sair: '))
print('Saida OK!!!')
