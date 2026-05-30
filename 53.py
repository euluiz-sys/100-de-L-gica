total_homens = 0
total_mulheres = 0
soma_idades_grupo = 0
soma_idades_homens = 0
mulheres_mais_20 = 0
for contador in range(1, 6):
    idade = int(input(f"Digite a idade da {contador}ª pessoa: "))
    sexo = input(f"Digite o sexo da {contador}ª pessoa (M/F): ").strip().upper()
    soma_idades_grupo += idade
    if sexo == 'M':
        total_homens += 1
        soma_idades_homens += idade
    elif sexo == 'F':
        total_mulheres += 1
        if idade > 20:
            mulheres_mais_20 += 1
media_grupo = soma_idades_grupo / 5
if total_homens > 0:
    media_homens = soma_idades_homens / total_homens
else:
    media_homens = 0
print(f"a) Quantidade de homens cadastrados: {total_homens}")
print(f"b) Quantidade de mulheres cadastradas: {total_mulheres}")
print(f"c) Média de idade do grupo: {media_grupo:.1f} anos")
if total_homens > 0:
    print(f"d) Média de idade dos homens: {media_homens:.1f} anos")
else:
    print("d) Média de idade dos homens: Não houve homens cadastrados.")
print(f"e) Quantidade de mulheres com mais de 20 anos: {mulheres_mais_20}")