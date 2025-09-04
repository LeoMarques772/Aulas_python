print ("Olá! Vamos descobrir quantos anos você tera no futuro.")

nome = input ("Qual o seu nome?");
idade = input ("Quantos anos você tem." +nome+ "?");

idade = int(idade);

anos_futuros = int(input("Em quantos anos no futuro você quer saber sua idade?"));

idade_futura = idade + anos_futuros
print (nome +",daqui a", anos_futuros,"anos, você terá", idade_futura,"anos!");