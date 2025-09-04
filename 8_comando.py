print (" Reajuste sálarial - Empresa com 25 Funcionários");

for i in range (1,6):
    print (f"/ Funcionarios {i}");
    salario = float(input(f"Digite o sálario atual: R$"));

    if salario <1500:
        reajuste = salario *0.30
        novo_salario = salario + reajuste
        print (f"Salário com reajuste de 30%: R$ {novo_salario:.2f}")
    else:
        print ("Este funcionário não tem direito ao aumento.");