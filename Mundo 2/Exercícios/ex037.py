print('-=-'*15)
num = int(input('Digite um número inteiro qualquer: '))
print('-=-'*15)
print('''Escolha uma base de conversão: 
[ 1 ] - Binária
[ 2 ] - Octal
[ 3 ] - Hexadecimal''')
print('-=-'*15)
esc = int(input('Escolha: '))
print('-=-'*15)
if esc==1:
    print(f'O número {num} em binário é {bin(num)[2:]}')
elif esc==2:
    print(f'O número {num} em octal é {oct(num)[2:]}')
elif esc==3:
    print(f'O número {num} em hexadecimal é {hex(num)[2:]}')
else:
    print('Opção inválida.')
print('-=-'*15)