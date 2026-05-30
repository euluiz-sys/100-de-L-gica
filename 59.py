maior_idade = 0
total_homens = 0
soma_idade_homens = 0
menor_idade_mulher = 0
mulheres_cadastradas = 0
while True:
    idade = int(input("Digite a idade: "))
    sexo = input("Digite o sexo (M/F): ").strip().upper()
    if idade > maior_idade:
        maior_idade = idade
    if sexo == 'M':
        total_homens += 1
        soma_idade_homens += idade
    elif sexo == 'F':
        if mulheres_cadastradas == 0:
            menor_idade_mulher = idade
        else:
            if idade < menor_idade_mulher:
                menor_idade_mulher = idade
        mulheres_cadastradas += 1
    continuar = input("Deseja continuar cadastrando? (S/N): ").strip().upper()
    if continuar == 'N':
        break
print(f"\n--- RELATÓRIO FINAL ---")
print(f"a) A maior idade lida foi de {maior_idade} anos.")
print(f"b) Quantidade de homens cadastrados: {total_homens}")
if mulheres_cadastradas > 0:
    print(f"c) A idade da mulher mais jovem é de {menor_idade_mulher} anos.")
else:
    print("c) A idade da mulher mais jovem: Nenhuma mulher foi cadastrada.")
if total_homens > 0:
    media_homens = soma_idade_homens / total_homens
    print(f"d) A média de idade entre os homens é de {media_homens:.1f} anos.")
else:
    print("d) A média de idade entre os homens: Nenhum homem foi cadastrado.")