print('Taboada\n')
n = int(input('Digite um número: '))

for i in range(1, 21):
    # print(f'{n}x{i}={n*i}')
    print((' '*(i+1))+'*'*(i-1))
""" 
for i in range(6, 0, -1): # Ele não considera o último número
    print(i)
print('FIM')
    'i' é o contador
    O primeiro é o começo, o segundo é o fim e o terceiro é a ordem de como ele  vai seguir, seja de 2 em 2, seja de -1 em -1, etc
"""