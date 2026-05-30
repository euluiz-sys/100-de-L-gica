import random
vetor = []
for posicao in range(30):
    vetor.append(random.randint(1, 15))
print("--- SISTEMA DE BUSCA EM VETOR ---")
print("O computador preencheu 30 posições com números de 1 a 15.")
chave = int(input("Digite o número (chave) que você deseja buscar: "))
print("\n--- INICIANDO VARREDURA ---")
print(f"Vetor gerado: {vetor}\n")
vezes_sorteada = 0
for posicao in range(30):
    if vetor[posicao] == chave:
        print(f"ALERTA: Chave {chave} encontrada na POSIÇÃO {posicao}!")
        vezes_sorteada += 1
print("\n--- RESUMO DA BUSCA ---")
if vezes_sorteada > 0:
    print(f"A chave {chave} foi sorteada pelo computador {vezes_sorteada} vez(es).")
else:
    print(f"A chave {chave} não foi sorteada nenhuma vez neste vetor.")