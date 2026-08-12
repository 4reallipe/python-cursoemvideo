print('='*15, ' Loja ', '='*15)
valor = float(input('Digite o valor à ser pago: R$'))
print('''[ 1 ] - À vista no Dinheiro/Cheque
[ 2 ] - Cartão''')
pagamento = int(input('Qual a forma de pagamento?'))
print('='*36)
if pagamento == 1:
    print(f'Valor à ser pago com desconto de 10%: {valor - (valor * 0.10):.2f}R$')
elif pagamento == 2:
    vezes = int(input('[ 1 ] - À vista\n[ 2 ] - Parcelar em 2x\n[ 3 ] - Parcelar em 3x ou mais(Com juros)\nSua escolha: '))
    if vezes == 1:
        valorf = valor - (valor * 0.05)
        print(f'Valor à ser pago com desconto de 5%: {valorf}R$')
    elif vezes == 2:
        print(f'Valor à ser pago: {valor}R$')
    elif vezes == 3:
        valorf = valor + (valor * 0.20)
        parcelas = int(input('Quantas parcelas? x'))
        print(f'Sua compra será parcelada em {parcelas} vezes de {valorf/parcelas:.2f}R$\n Valor à ser pago: {valorf}R$')
    else:
        print('Opção inválida.')
else:
    print('Opção inválida.')
print(f'Valor da sua compra: {valor}R$')
print('='*36)