print ( " Sistema de Preços");

cardapio = {
    1: {"nome": "Café", "preço": 3.50},
    2: {"nome": "Sanduiche", "preço": 7.00},
    3: {"nome": "Suco", "preço": 5.00},
    4: {"nome": "Bolo", "preço": 4.00},
    5: {"nome": "Salgado", "preço": 4.50}
}

print ("/n---Cardápio---");
for codigo, item in cardapio.items():
    print (f"{codigo} - {item['nome']}(R$ {item['preço']:.2f})")
print ("0 - encerrar pedido");

total_geral = 0

while True:
    codigo = int(input("/ Digite o código do item (0 para encerrar):"))

    if codigo == 0:
        break

    if codigo in cardapio:
        quantidade = int(input("Digite a quantidade:"))
        preco = cardapio [codigo]["preço"]
        subtotal = preco * quantidade
        total_geral += subtotal
        print (f"{quantidade} x {cardapio[codigo]['nome']} - Subtotal: R${subtotal:.2f}");
    else:
        print("Código inválido! Tente novamente.");

print (f"/nTotal geral do pedido R$ {total_geral:.2f}");
print ("Obrigado pela preferência!");