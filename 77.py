nomes = []
for contador in range(1, 8):
    nome = input(f"Digite o {contador}º nome: ").strip()
    nomes.append(nome)
print("--- LISTAGEM DE NOMES (ORDEM INVERSA) ---")
for posicao in range(6, -1, -1):
    print(nomes[posicao])