nomes = []
idades = []
for contador in range(1, 10):
    nome = input(f"Digite o nome da {contador}ª pessoa: ").strip()
    idade = int(input(f"Digite a idade de {nome}: "))
    nomes.append(nome)
    idades.append(idade)
print("\n--- LISTAGEM DE MENORES DE IDADE ---")
menores_encontrados = False
for posicao in range(9):
    if idades[posicao] < 18:
        print(f"Nome: {nomes[posicao]:<15} | Idade: {idades[posicao]} anos")
        menores_encontrados = True
if not menores_encontrados:
    print("Nenhuma pessoa menor de idade foi cadastrada neste grupo.")