# DESAFIO-019
# Um professor quer sortear um dos seus quatro alunos para apagar o quadro.
# Faça um programa que ajude ele, lendo o nome deles e escrevendo o nome
# do escolhido.

from random import choice
from django.template.defaultfilters import upper

print('Sorteio de 1 entre uma lista de 4 alunos para limmpar o quadro.')
aluno1 = str(input("Digite o nome do aluno1: "))
aluno2 = str(input("Digite o nome do aluno2: "))
aluno3 = str(input("Digite o nome do aluno3: "))
aluno4 = str(input("Digite o nome do aluno4: "))
continua = 'S'
while continua == 'S':
  sorteio = choice([aluno1, aluno2, aluno3, aluno4])
  print("O aluno sorteado foi {}".format(sorteio))
  continua = upper(str(input("Deseja continuar? [S/N] ")))
