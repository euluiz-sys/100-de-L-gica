idades = []
soma_idades = 0
maior_idade = 0
for contador in range(1, 9):
    idade = int(input(f"Digite a idade da {contador}ª pessoa: "))
    idades.append(idade)
    soma_idades += idade
    if contador == 1 or idade > maior_idade:
        maior_idade = idade
media = soma_idades / 8
posicoes_mais_25 = []
posicoes_maior_idade = []
for posicao in range(8):
    if idades[posicao] > 25:
        posicoes_mais_25.append(posicao)
    if idades[posicao] == maior_idade:
        posicoes_maior_idade.append(posicao)
print("\n--- RELATÓRIO DEMOGRÁFICO ---")
print(f"a) A média de idade das pessoas cadastradas é de {media:.1f} anos.")
if len(posicoes_mais_25) > 0:
    print(f"b) Pessoas com mais de 25 anos encontradas nas posições: {posicoes_mais_25}")
else:
    print("b) Pessoas com mais de 25 anos: Nenhuma pessoa atingiu esse critério.")
print(f"c) A maior idade digitada foi {maior_idade} anos.")
print(f"d) A maior idade foi encontrada nas posições: {posicoes_maior_idade}")