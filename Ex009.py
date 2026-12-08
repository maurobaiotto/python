# Desafio-009
# Faça um programa que leia um número inteiro qualquer e mostre na tela sua tabuada

n1 = int(input('Informe a tabuada: '))
print(f'Tabuada do {n1}')

print(f'{n1} X 1 = {n1 * 1}')
print(f'{n1} X 2 = {n1 * 2}')
print(f'{n1} X 3 = {n1 * 3}')
print(f'{n1} X 4 = {n1 * 4}')
print(f'{n1} X 5 = {n1 * 5}')
print(f'{n1} X 6 = {n1 * 6}')
print(f'{n1} X 7 = {n1 * 7}')
print(f'{n1} X 8 = {n1 * 8}')
print(f'{n1} X 9 = {n1 * 9}')
print(f'{n1} X 10 = {n1 * 10}')

print(f'Tabuada do {n1} - laço while')
contador = 1
while contador <= 10:
    print(f'{n1} X {contador} = {n1*contador}')
    contador += 1
print('Fim')

print(f'Tabuada do {n1} Laço FOR')
for contador in range(1, 11):
    print(f'{n1} X {contador} = {n1*contador}')
    contador += 1




