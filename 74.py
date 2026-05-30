vetor = []
for posicao in range(10):
    if posicao % 2 == 0:
        vetor.append(5)
    else:
        vetor.append(3)
print("Valores: ", end="")
for valor in vetor:
    print(f"{valor:<5}", end="")
print("\nÍndices: ", end="")
for indice in range(10):
    print(f"{indice:<5}", end="")
print()