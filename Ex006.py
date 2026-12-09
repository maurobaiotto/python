# DESAFIO-006
# Crie um algoritmo que leia um numero e mostre o seu dobro, triplo e quadrado
# Melhor forma se não for reutilizar variáveis depois
print('Programa que mostre o dobro, triplo e raiz quadrada de um inteiro')
num = int(input('Informe um número: '))
print(f'Numero: {num}\nDobro: {num*2}\nTriplo: {num*3}\nRaiz Quadrada de {num}: {num**(1/2):.2f} ')
# forma criando variáveis adicionais
d = num * 2
t = num * 3
r = num ** (1/2)
print('Numero: {}\ntriplo: {}\nRaiz Quadrada de {}: {:.2f}'.format(num, t, num, r))
# Testar se funciona
print(f'Raiz quadrada: {num**(0.5):.2f}')
print(f'Raiz quadrada: {pow(num,(1/2)):.2f}')