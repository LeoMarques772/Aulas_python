print ("== Verificador de preços pagos ==");
contador = 0;
for i in range (1,11):
    preco = float(input(f"Digite o preço pago pela pessoa {i}: R$"));
    if preco < 80:
        contador += 1
print (f"/n Quantidade de pessoas que pagaram menos de R$ 80,00: {contador}");