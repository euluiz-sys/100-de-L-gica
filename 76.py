import random
vetor = []
for posicao in range(7):
    numero_sorteado = random.randint(1, 100)
    vetor.append(numero_sorteado)
print("Valores: ", end="")
for valor in vetor:
    print(f"{valor:<5}", end="")
print("\nÍndices: ", end="")
for indice in range(7):
    print(f"{indice:<5}", end="")
print()