mercadorias = float(input('Informe o valor: '))
metodo_de_pagamento = input("Qual sera o metodo de pagamento?: ").lower()

if mercadorias > 250 and metodo_de_pagamento == 'a vista':
    desconto = mercadorias * 0.16
    valor_total = mercadorias - desconto
    print(f'O valor total a pagar é de {valor_total}')
else:
    print(f'Sem desonto para vocé, valor total a pagar {mercadorias}')