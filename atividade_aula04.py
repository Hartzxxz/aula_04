mercadorias = float(input('Informe o valor: '))

if mercadorias >= 250:
    desconto = mercadorias * 0.16
    valor_total = mercadorias - desconto
    print(f'O valor total a pagar é de {valor_total}')
else:
    print(f'Sem desonto para vocé, valor total a pagar {mercadorias}')