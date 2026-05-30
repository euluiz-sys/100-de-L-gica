total_mulheres = 0
soma_peso_mulheres = 0.0
homens_mais_100kg = 0
maior_peso_homens = 0.0
total_homens = 0
for contador in range(1, 11):
    sexo = input(f"Digite o sexo da {contador}ª pessoa (M/F): ").strip().upper()
    peso = float(input(f"Digite o peso da {contador}ª pessoa em Kg: "))
    if sexo == 'F':
        total_mulheres += 1
        soma_peso_mulheres += peso
    elif sexo == 'M':
        total_homens += 1
        if peso > maior_peso_homens:
            maior_peso_homens = peso
        if peso > 100:
            homens_mais_100kg += 1
print("\n--- RELATÓRIO FINAL ---")
print(f"a) Total de mulheres cadastradas: {total_mulheres}")
print(f"b) Quantidade de homens que pesam mais de 100Kg: {homens_mais_100kg}")
if total_mulheres > 0:
    media_mulheres = soma_peso_mulheres / total_mulheres
    print(f"c) A média de peso entre as mulheres é de: {media_mulheres:.2f}Kg")
else:
    print("c) A média de peso entre as mulheres: Nenhuma mulher foi cadastrada.")
if total_homens > 0:
    print(f"d) O maior peso registrado entre os homens foi de: {maior_peso_homens:.2f}Kg")
else:
    print("d) O maior peso entre os homens: Nenhum homem foi cadastrado.")