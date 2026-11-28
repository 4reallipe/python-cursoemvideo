menor = float(0)
maior = float(0)
pessoamenor = 0
pessoamaior = 0
for i in range(1,6):
    print('-=-'*2, f'{i}ª Pessoa', '-=-'*2)
    peso = float(input('Peso em KG: '))
    
    if i == 1:
        menor = peso
    if peso>maior:
        maior = peso
        pessoamaior = i 
    if peso<menor:
        menor = peso
        pessoamenor = i
print('-=-'*10)
print(f'\nA pessoa de maior peso foi a {pessoamaior}ª com {maior} Kg.')
print(f'A pessoa de menor peso foi a {pessoamenor}ª com {menor} Kg.')
print('-=-'*10)