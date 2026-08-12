print('-=-'*12)
peso = float(input('Digite seu peso (kg): '))
altura = float(input('Digite sua altura (metros): '))

imc = peso / altura ** 2

print(f'Sua altura: {altura:.2f}m\nSeu peso: {peso:.0f}Kg\nSeu IMC: {imc:.2f}\nVocê está', end=' ')
if imc<18.5:
    print('abaixo do peso.')
elif 18.5 <= imc < 25:
    print('com o peso ideal.')
elif 25 <= imc < 30:
    print('com sobrepeso.')
elif 30 <= imc < 40:
    print('com obesidade.')
else:
    print('com obesidade mórbida.')
print('-=-'*12)