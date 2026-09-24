frase = input('Digite uma frase sem acentos: ').replace(' ', '')

if frase[::-1]==frase:
    print('É uma frase palíndroma')
else:
    print('Não é uma frase não palíndroma')
