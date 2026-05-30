import random
vetor = []
for posicao in range(20):
    vetor.append(random.randint(0, 99))
print("--- VETOR ORIGINAL (DESORDENADO) ---")
print(vetor)
vetor.sort()
print("\n--- VETOR FINAL (ORDEM CRESCENTE) ---")
print(vetor)