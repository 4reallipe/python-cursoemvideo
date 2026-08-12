from time import sleep
from random import choice

# início

jokenpo = ['pedra', 'papel', 'tesoura']
maquina = choice(jokenpo)

print('-=-'*4, ' Jokenpô ', '-=-'*4)

# escolha

usuario = str(input('Escolha: ')).strip().lower()
if usuario not in jokenpo:
    print('Opção inválida.')
    print('-=-' * 10)
    exit()
print('-=-'*10)
print('Jo', end='')
sleep(0.5)
print('Ken', end='')
sleep(0.5)
print('Po!!!')
print('-=-'*10)

# resultado

print(f'Sua escolha: [ {usuario.title()} ]')
print(f'Escolha da máquina: [ {maquina.title()} ]\nResultado: ', end='')
if usuario == jokenpo[0] and maquina == jokenpo[2]:
    print('Ganhou')
elif usuario == jokenpo[1] and maquina == jokenpo[0]:
    print('Ganhou')
elif usuario == jokenpo[2] and maquina == jokenpo[1]:
    print('Ganhou')
elif usuario == maquina:
    print('Empate.')
else:
    print('Perdeu')
print('-=-'*10)
