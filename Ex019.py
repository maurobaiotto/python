# DESAFIO-019
# Um professor quer sortear um dos seus quatro alunos para apagar o quadro.
# Faça um programa que ajude ele, lendo o nome deles e escrevendo o nome
# do escolhido.

from random import choice

from django.template.defaultfilters import upper

aluno1 = str(input("Digite o nome do aluno: "))
aluno2 = str(input("Digite o nome do aluno: "))
aluno3 = str(input("Digite o nome do aluno: "))
aluno4 = str(input("Digite o nome do aluno: "))
continua = 'S'
while continua == 'S':
  sorteio = choice([aluno1, aluno2, aluno3, aluno4])
  print("O aluno sorteado foi {}".format(sorteio))
  continua = upper(str(input("Deseja continuar? [S/N] ")))
