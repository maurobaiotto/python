# Desafio 3 - Crie um programa que leia dois números e mostre a soma entre eles

n1 = int(input('Digite um valor: '))
n2 = int(input('Digite outro valor: '))
s1 = n1 + n2
print('Soma: {}+{}={}'.format(n1, n2, s1))
print('A soma entre {} e {} é {}'.format(n1, n2, n1+n2))

n3 = float(input('Digite um valor: '))
n4 = float(input('Digite outro valor: '))
s2 = n3 + n4
print('Soma: {}+{}={}'.format(n3, n4, s2))
print('A soma entre {} e {} é {}'.format(n3, n4, n3 + n4))
print(f'Soma: {n3}+{n4}={s2:.2f}')
print('Soma: {}+{}={}'.format(n3, n4, round(s2,2)))

# + Adição, - Subtração, * Multiplicação, / divisão, ** Potência, // Divisão inteira e % Resto da divisão(Mod)

# Precedência
# 1 ()
# 2 **
# 3 * / // %
# 4 + -
