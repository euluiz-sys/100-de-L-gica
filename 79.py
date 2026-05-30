vetor = []
for contador in range(1, 11):
    numero = int(input(f"Digite o {contador}º número inteiro: "))
    vetor.append(numero)
print("\n--- ANÁLISE DE NÚMEROS PARES ---")
pares_encontrados = False
for posicao in range(10):
    if vetor[posicao] % 2 == 0:
        print(f"Número PAR encontrado: {vetor[posicao]} (Armazenado na POSIÇÃO {posicao})")
        pares_encontrados = True
if not pares_encontrados:
    print("Nenhum número par foi digitado neste vetor.")