print ("== Cálculo da Altura Média de 30 Alunos ==");

soma_altura = 0

for i in range (1, 11):
    altura = float(input(f"Digite a altura do aluno {i} (em metros):"));
    soma_altura += altura

media_altura = soma_altura /10

print (f"/ A altura média da turma é: {media_altura:.2f} metros");