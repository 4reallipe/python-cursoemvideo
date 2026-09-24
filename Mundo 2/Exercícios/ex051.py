print('CÁLCULO DE PROGRESSÃO ARITMÉTICA')
pt = int(input('Primeiro termo: '))
r = int(input('Razão: '))

print(pt, end=' -> ')
for c in range(1, 10):
    pt += r
    print(pt, end=' -> ')
print('Acabou')