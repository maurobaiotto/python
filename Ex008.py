# DESAFIO-008
# Escreva um programa que leia um valor em metros e o exiba convertido em centimetros e milimetros

num = float(input('Metros: '))
cm  = num * 100
mm = num * 1000
km = num / 1000
hm = num / 100
dm = num / 10
print(f'km: {num / 1000}\nhm: {num / 100}\ndam: {num / 10}')
print(f'm: {num}\ndm: {num*10:.0f}\ncm: {num*100:.0f}\nmm: {num*1000:.0f} ')
