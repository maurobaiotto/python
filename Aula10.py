nome = str(input('Qual é o seu nome? '))
if nome == 'Mauro':
    print('Bem Vindo', nome,'!')
else:
    print(f'Que nome comum {nome}.')
print(f'Bom dia {nome}!!')

n1 = float(input('Qual a primeira nota: '))
n2 = float(input('Qual a segunda nota: '))
media = (n1 + n2) / 2
print(f'A sua media foi {media:.1f} - ', 'Aprovado.' if media >= 6 else 'Reprovado.')
if media >= 6.0:
    print('Sua média foi boa - PARABENS!!!')
else:
    print('Sua média foi ruim - ESTUDE MAIS!!!')
print('FIM')