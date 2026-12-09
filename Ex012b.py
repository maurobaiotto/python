print('Cálculo de desconto')

try:
    vlrprod = float(input('Informe o valor do produto: R$ '))
    desconto = float(input('Informe o desconto (%): '))

    if vlrprod < 0 or desconto < 0 or desconto > 100:
        print('Erro - Valores inválidos!')
        exit()

    vlrfinal = vlrprod - (vlrprod * desconto / 100)

    print('-' * 30)
    print('Valor do produto: R$ {:.2f}'.format(vlrprod))
    print('Desconto: {:.1f}%'.format(desconto))
    print('Valor final: R$ {:.2f}'.format(vlrfinal))

except ValueError:
    print('Erro - Informe apenas valores numéricos!')
