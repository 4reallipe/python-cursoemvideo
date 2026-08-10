from datetime import date

# escolha de sexo
print('-=-'*18)
sexo = str(input('Digite seu sexo [M/F]: ')).strip().lower()
# feminino
if sexo == 'f':
    print('Não precisa se alistar.')
# masculino
elif sexo == 'm':
    nascimento = int(input('Digite o ano que nasceu: '))
    hoje = date.today().year
    idade = hoje-nascimento

    # output
    print(f'\nQuem nasceu em {nascimento} tem {idade} anos em {hoje}')

    if idade == 18:
        print('Deve se alistar')
    elif idade > 18:
        print(f'''Devia ter se alistado há {idade-18} anos
Ano que devia ter se alistado: {hoje+(18-idade)}
    ''')
    else:
        print(f'''Ainda faltam {18-idade} anos para o alistamento
Ano para se alistar: {hoje+(18-idade)}
    ''')
# Opção inválida
else:
    print('Opção inválida.')
print('-=-'*18)