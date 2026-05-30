vetor = []
for posicao in range(10):
    valor = 9 - posicao
    vetor.append(valor)
print("Valores: ", end="")
for valor in vetor:
    print(f"{valor:<5}", end="")
print("\nÍndices: ", end="")
for indice in range(10):
    print(f"{indice:<5}", end="")
print()