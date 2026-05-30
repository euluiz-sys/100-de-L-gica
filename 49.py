pares = 0
impares = 0
for contador in range(1, 7):
    numero = int(input(f"Digite o {contador}º número inteiro: "))
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1
print(f"Total de números PARES digitados: {pares}")
print(f"Total de números ÍMPARES digitados: {impares}")