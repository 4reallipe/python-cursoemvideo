print('-=-'*11)
n1 = float(input('Digite a primeira nota: '))
n2 = float(input('Digite a segunda nota: '))
nota = (n1 + n2) / 2
print('-=-'*11)
print(f'Primeira nota: {n1}\nSegunda nota: {n2}')
if nota >= 7:
    print('Aprovado!')
elif 7 > nota >= 5:
    print('Recuperação...')
elif nota < 5:
    print('Reprovado...')
print(f'Média final: {(n1+n2)/2:.1f}')
print('-=-'*11)