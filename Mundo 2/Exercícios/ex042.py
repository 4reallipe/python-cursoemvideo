print('-=-'*17)
r1 = float(input('Digite o comprimento da primeira reta: '))
r2 = float(input('Digite o comprimento da segunda reta: '))
r3 = float(input('Digite o comprimento da terceira reta: '))
print('-=-'*17)

if r3 + r2 > r1 and  r3 + r1 > r2 and r2 + r1 > r3:
    print('Pode formar um triângulo.')
    if r1 == r2  == r3:
        print('O triângulo a ser formado é um triângulo Equilátero')
    elif r1==r2 or r1==r3:
        print('O triângulo a ser formado é um triângulo Isóceles')
    else:
        print('O triângulo a ser formado é um triângulo Escaleno')
else:
    print('Não pode formar um triângulo.')
print('-=-'*17)