notas = []
soma_notas = 0.0
maior_nota = 0.0
for contador in range(1, 11):
    nota = float(input(f"Digite a nota do {contador}º aluno: "))
    notas.append(nota)
    soma_notas += nota
    if contador == 1 or nota > maior_nota:
        maior_nota = nota
media_turma = soma_notas / 10
alunos_acima_media = 0
posicoes_maior_nota = []
for posicao in range(10):
    if notas[posicao] > media_turma:
        alunos_acima_media += 1
    if notas[posicao] == maior_nota:
        posicoes_maior_nota.append(posicao)
print("\n--- RELATÓRIO DA TURMA ---")
print(f"a) A média da turma é de: {media_turma:.2f}")
print(f"b) Quantidade de alunos acima da média da turma: {alunos_acima_media}")
print(f"c) A maior nota digitada foi: {maior_nota:.2f}")
print(f"d) A maior nota foi encontrada nas posições: {posicoes_maior_nota}")