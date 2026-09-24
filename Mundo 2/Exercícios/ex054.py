from datetime import datetime
maioridade = 0
atual = datetime.today().year
print('=-='*12)
for cont in range(1,8):
    ano = int(input(f'Digite o {cont}º ano de nascimento: \n'))
    if atual-ano >= 21:
        maioridade += 1
print('=-='*12)
print(f'\nVocê informou {cont} idades, sendo, \nentre eles {maioridade} pessoas da maioridade\n')
print('=-='*12)
