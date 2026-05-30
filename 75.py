vetor = [1, 1]
for posicao in range(2, 16):
    proximo_termo = vetor[posicao - 1] + vetor[posicao - 2]
    vetor.append(proximo_termo)
print("Valores: ", end="")
for valor in vetor:
    print(f"{valor:<6}", end="")
print("\nÍndices: ", end="")
for indice in range(16):
    print(f"{indice:<6}", end="")
print()