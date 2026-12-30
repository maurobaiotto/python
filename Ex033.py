# DESAFIO-033
# Faça um programa que leia três números e mostre qual o maior e qual o menor
print('DESAFIO 033 - Leia 3 números e diga qual o maior e qual o menor')
n1 = int(input('Numero 1: '))
n2 = int(input('Numero 2: '))
n3 = int(input('Numero 3: '))
print(f'Lista {n1} {n2} {n3}')
if n1 > n2 and n1 > n3:
    print(f'{n1} é o maior')
    if n2 > n3:
        print(f'{n3} é o menor')
    else:
        print(f'{n2} é o menor')
if n2 > n1 and n2 > n3:
    print(f'{n2} é o maior')
    if n3 > n1:
        print(f'{n1} é o menor')
    else:
        print(f'{n3} é o menor')
if n3 > n1 and n3 > n2:
    print(f'{n3} é o maior')
    if n1 > n2:
        print(f'{n2} é o menor')
    else:
        print(f'{n1} é o menor')
print('FIM - DESAFIO 033')
