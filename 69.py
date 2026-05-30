primeiro_termo = int(input("Digite o primeiro termo da PA: "))
razao = int(input("Digite a razão da PA: "))
soma_pa = 0
termo_atual = primeiro_termo
print("Sequência da PA: ", end="")
for contador in range(1, 11):
    print(f"{termo_atual} ", end="")
    soma_pa += termo_atual
    termo_atual += razao
print("\n--- RESULTADO FINAL ---")
print(f"O somatório de todos os 10 valores da sequência é: {soma_pa}")