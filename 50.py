import random
sorteados = []
acima_de_5 = 0
divisiveis_por_3 = 0
for contador in range(20):
    numero = random.randint(0, 10)
    sorteados.append(numero)
    if numero > 5:
        acima_de_5 += 1
    if numero % 3 == 0:
        divisiveis_por_3 += 1
print(f"Os 20 números sorteados foram: {sorteados}")
print(f"Quantidade de números acima de 5: {acima_de_5}")
print(f"Quantidade de números divisíveis por 3: {divisiveis_por_3}")