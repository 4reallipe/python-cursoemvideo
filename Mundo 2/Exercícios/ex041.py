from datetime import date
print('-=-'*10)
ano = int(input('Digite o ano que nasceu: '))
hoje = date.today().year
idade = (hoje-ano)
print('-=-'*10)

print(f'Sua idade: {hoje-ano}')
if idade<9:
    print('Classificação: [ Mirim ]')
elif 14 > idade >= 9:
    print('Classificação: [ Infantil ]')
elif 19 > idade >= 14:
    print('Classificação: [ Junior ]')
elif 25 > idade >= 19:
    print('Classificação: [ Sênior ]')
else:
    print('Classificação: [ Master ]')
print('-=-'*10)