nomes = []
sexos = []
salarios = []
for contador in range(1, 6):
    nome = input(f"Digite o nome do {contador}º funcionário: ").strip()
    sexo = input(f"Digite o sexo de {nome} (M/F): ").strip().upper()
    salario = float(input(f"Digite o salário de {nome} em R$: "))
    nomes.append(nome)
    sexos.append(sexo)
    salarios.append(salario)
print("\n--- MULHERES COM SALÁRIO ACIMA DE R$ 5000.00 ---")
mulheres_bem_remuneradas = False
for posicao in range(5):
    if sexos[posicao] == 'F' and salarios[posicao] > 5000:
        print(f"Nome: {nomes[posicao]:<15} | Salário: R$ {salarios[posicao]:.2f}")
        mulheres_bem_remuneradas = True
if not mulheres_bem_remuneradas:
    print("Nenhuma funcionária atende a ambos os critérios exigidos no momento.")