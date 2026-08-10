valor = float(input('Digite o valor à ser pago: R$'))
pagamento = str(input('Qual a forma de pagamento?')).strip().title()

if pagamento=='Dinheiro' or pagamento=='Cheque':
    print(f'Valor à ser pago: {valor - (valor * 0.10):.2f}R$')
elif pagamento=='Cartão':
    vezes = int(input('Quantas vezes no cartão (1x=à vista)? '))
    if vezes==1:
        print(f'Valor à ser pago: {valor - (valor * 0.05):.2f}R$')
    elif vezes==2:
        print(f'Valor à ser pago: {valor:.2f}R$')
    else:
        print(f'Valor à ser pago: {valor + (valor * 0.10):.2f}R$')