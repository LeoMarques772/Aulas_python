print ("==Verificador de Aprovação de Aluno==");

nota1 = float(input("Digite a primeira nota: "));
nota2 = float(input("Digite a segunda nota: "));
nota3 = float(input("Digite a terceita nota:"));

media = (nota1 + nota2 + nota3) /3

print (f"Sua média foi: {media:.2f}");

if media>=7.0:
    print ("Parabéns! você foi APROVADO");
else:
    print ("Você foi REPROVADO. Estude mais na próxima vez.");5
