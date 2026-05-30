nome_mais_velho = ""
maior_idade_geral = 0
nome_mulher_jovem = ""
menor_idade_mulher = 0
mulheres_cadastradas = 0
soma_idades = 0
total_pessoas = 0
homens_mais_30 = 0
mulheres_menos_18 = 0
while True:
    nome = input("Digite o nome: ").strip()
    idade = int(input("Digite a idade: "))
    sexo = input("Digite o sexo (M/F): ").strip().upper()
    soma_idades += idade
    total_pessoas += 1
    if total_pessoas == 1 or idade > maior_idade_geral:
        maior_idade_geral = idade
        nome_mais_velho = nome
    if sexo == 'M':
        if idade > 30:
            homens_mais_30 += 1
    elif sexo == 'F':
        if mulheres_cadastradas == 0 or idade < menor_idade_mulher:
            menor_idade_mulher = idade
            nome_mulher_jovem = nome
        mulheres_cadastradas += 1
        if idade < 18:
            mulheres_menos_18 += 1
    continuar = input("Deseja continuar cadastrando? (S/N): ").strip().upper()
    if continuar == 'N':
        break
print("\n--- RELATÓRIO FINAL ---")
print(f"a) O nome da pessoa mais velha é {nome_mais_velho} ({maior_idade_geral} anos).")
if mulheres_cadastradas > 0:
    print(f"b) O nome da mulher mais jovem é {nome_mulher_jovem} ({menor_idade_mulher} anos).")
else:
    print("b) O nome da mulher mais jovem: Nenhuma mulher foi cadastrada.")
if total_pessoas > 0:
    media_grupo = soma_idades / total_pessoas
    print(f"c) A média de idade do grupo é de {media_grupo:.1f} anos.")
else:
    print("c) A média de idade do grupo: Nenhum dado foi inserido.")
print(f"d) Quantidade de homens com mais de 30 anos: {homens_mais_30}")
print(f"e) Quantidade de mulheres com menos de 18 anos: {mulheres_menos_18}")