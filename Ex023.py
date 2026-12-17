#DESAFIO-023
#Faça um programa que leia um numero de 0 a 9999 e mostre na
# tela cada um dos digitos separados.
#Ex:
#Digite um número: 1834
#unidade: 4
#dezena: 3
#centena: 8
#milhar: 1

num = input('Informe um número: ')
print(num)
tam = len(num)
print(tam)
if tam >= 1:
    print(f'Unidade: {str(num[tam - 1])}')
if tam >= 2:
    print(f'Dezena:  {str(num[tam - 2])}')
if tam >= 3:
    print(f'Centena: {str(num[tam - 3])}')
if tam >= 4:
    print(f'Milhar:  {str(num[tam - 4])}')

#Tentando com string

print(f'Tamanho do número: {str(len(num))}')
while tam > 0:
    print(f'{num[tam - 1]}')
    tam -= 1

# Guanabara

num1 = int(input('Entre com o número: '))
print(num1)
u = num1 // 1 % 10
d = num1 // 10 % 10
c = num1 // 100 % 10
m = num1 // 1000 % 10
print(f'Analisando o número: {str(num1)}')
print(f'Unidade: {u}')
print(f'Dezena:  {d}')
print(f'Centena: {c}')
print(f'Milhar:  {m}')
print(f'Unidade: {u}\nDezena:  {d}\nCentena: {c}\nMilhar:  {m}')
