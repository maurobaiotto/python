tempo = int(input("Quantos anos tem seu carro? "))
if tempo <= 3:
    print('Carro novo')
else:
    print('Carro velho')
# Outra forma
print('Carro novo' if tempo <= 3 else 'Carro velho')
print('---FIM---')

n1 = float(input('Informe a primeira nota: '))
n2 = float(input('Informe a segunda nota: '))
n3 = float(input('Informe a terceira nota: '))
n4 = float(input('Informe a quarta nota: '))
media = (n1 + n2 + n3 + n4) / 4
print('media:', media)
if media > 70:
    print('Aprovado')
else:
    print('Reprovado')

print('Aprovado!!!' if media >= 70 else 'Reprovado!!!')