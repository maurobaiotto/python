nome = input('Digite seu nome: ')
print(f'Prazer em te conhecer {nome:20}!')
print(f'Prazer em te conhecer {nome:>20}!')
print(f'Prazer em te conhecer {nome:<20}!')
print(f'Prazer em te conhecer {nome:^20}!')
print(f'Prazer em te conhecer {nome:=^20}!')

n1 = int(input('Um Valor: '))
n2 = int(input('Outro Valor: '))
soma = n1 + n2
sub = n1 - n2
mult = n1 * n2
div = n1 / n2
resto = n1 % n2
e = n1 ** n2
print(f'A soma vale {n1 + n2}')
print('A soma vale {}'.format(n1 + n2))
print(f'Soma: {soma}', end=' ')
print(f'Subtração: {sub}', end=' ')
print(f'Multiplicação: {mult}')
print(f'Divisão: {div}')
print(f'Resto: {resto}')
print(f'A soma é {soma} , subtração é {sub} , multiplicação é {mult} , potencia {e}')

