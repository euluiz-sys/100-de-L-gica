soma_idades = 0
maiores_18 = 0
menores_5 = 0
maior_idade = 0
for contador in range(1, 11):
    idade = int(input(f"Digite a idade da {contador}ª pessoa: "))
    soma_idades += idade
    if idade > 18:
        maiores_18 += 1
    if idade < 5:
        menores_5 += 1
    if contador == 1:
        maior_idade = idade
    else:
        if idade > maior_idade:
            maior_idade = idade
media = soma_idades / 10
print(f"a) A média de idade do grupo é de {media:.1f} anos.")
print(f"b) Quantidade de pessoas com mais de 18 anos: {maiores_18}")
print(f"c) Quantidade de pessoas com menos de 5 anos: {menores_5}")
print(f"d) A maior idade lida foi: {maior_idade} anos.")