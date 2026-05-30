total_alunos = 0
soma_idades = 0
while True:
    idade = int(input("Digite a idade do aluno (ou 999 para parar): "))
    if idade == 999:
        break
    total_alunos += 1
    soma_idades += idade
if total_alunos > 0:
    media = soma_idades / total_alunos
    print(f"Total de alunos na turma: {total_alunos}")
    print(f"A média de idade do grupo é de {media:.1f} anos.")
else:
    print("Nenhum aluno foi registrado no sistema.")