med = 0
menos = 0
maior = 0

for i in range(0, 4):
    print('=-='*5, f'{i+1}ª Pessoa', '=-='*5)
    nome = input('nome: ')
    idade = int(input('idade: '))
    sexo = input('sexo[M/F]: ').strip().lower()
    
    med += idade
    
    if sexo[0] == 'f' and idade<=20:
        menos += 1
        
    if idade>maior and sexo == 'm':
        maiornome = nome
        maior = idade
        

print(f'Foram informadas {menos} Mulheres com menos de 20 anos\nA média de idade é {med/4:.1f} anos\nO homem mais velho tem {maior} anos e se chama {maiornome}')