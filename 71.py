vetor = []
for posicao in range(8):
    vetor.append(999)
print("Valores: ", end="")
for valor in vetor:
    print(f"{valor:<5}", end="")
print("\nÍndices: ", end="")
for indice in range(8):
    print(f"{indice:<5}", end="")
print()