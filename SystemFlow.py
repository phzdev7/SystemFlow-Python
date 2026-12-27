print('==========================================')
print('                 SYSTEM FLOW')
print('==========================================')
print('\n 1 - pagar por produto')
print(' 2 - ver preço')
print(' 3 - sair')
print('==========================================')
r = input('RESPOSTA: ')

match r:
  case "1":
   print('==========================================')
   print('                PRODUTOS')
   print('==========================================')
   print(' [1] - Linguiça')
   print(' [2] - Carne')
   print(' [3] - Pão de alho')
   print('==========================================')

   produto = input('Resposta: ')
   match produto:
        case "1":
                print('==========================================')
                print('               CARRINHO')
                print('==========================================')
                print('PRODUTO - LINGUIÇA')
                print('PREÇO R$19,99')
                print('==========================================')
                preco_linguica = 19.99
                desconto = preco_linguica * 0.20
                total = preco_linguica - desconto
                print(f'PAGAR: R${total:.2f}')
        case "2":
                print('==========================================')
                print('               CARRINHO')
                print('==========================================')
                print('PRODUTO - CARNE')
                print('PREÇO R$59,99')
                print('==========================================')
                preco_carne = 59.99
                desconto = preco_carne * 0.20
                total = preco_carne - desconto
                print(f'PAGAR: R${total:.2f}')
        case "3":
                print('==========================================')
                print('               CARRINHO')
                print('==========================================')
                print('PRODUTO - PÃO DE ALHO')
                print('PREÇO R$49,99')
                print('==========================================')
                preco_paoDeAlho = 49.99
                desconto = preco_paoDeAlho * 0.20
                total = preco_paoDeAlho - desconto
                print(f'PAGAR: R${total:.2f}')
  case "2": 
    print('==========================================')
    print('               PREÇO')
    print('==========================================')    
    print('PRODUTO - LINGUIÇA     | R$19,99')
    print('PRODUTO - CARNE        | R$59,99')
    print('PRODUTO - PÃO DE ALHO  | R$49,99')
  case "3":
        print('ADEUS')
        exit()