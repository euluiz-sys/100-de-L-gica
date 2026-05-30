vetor = []
for contador in range(1, 16):
    numero = int(input(f"Digite o {contador}º número: "))
    vetor.append(numero)
print("\n--- VETOR COMPLETO ---")
print(f"Os valores digitados foram: {vetor}")
print("\n--- ANÁLISE DE MÚLTIPLOS DE 10 ---")
multiplos_encontrados = False
for posicao in range(15):
    if vetor[posicao] % 10 == 0:
        print(f"Múltiplo de 10 encontrado na POSIÇÃO {posicao} (Valor: {vetor[posicao]})")
        multiplos_encontrados = True
if not multiplos_encontrados:
    print("Nenhum múltiplo de 10 foi digitado neste vetor.")