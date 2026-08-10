from time import sleep
from random import choice

# início

jokenpo = ['pedra', 'papel', 'tesoura']
maquina = choice(jokenpo)

print('-=-'*10)
print('--'*5 ,'Jokenpô', '--'*5)
# escolha
usuario = str(input('Escolha: ')).strip().lower()
print('-=-'*10)
print('Calculando resultado...')
sleep(2)
print('-=-'*10)

# resultado

print(f'Sua escolha: [ {usuario.title()} ]')
print(f'Escolha da máquina: [ {maquina} ]')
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
