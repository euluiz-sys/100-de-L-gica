import random
numero_sorteado = random.randint(1, 5)
palpite = int(input("Adivinhe o número que o computador sorteou (entre 1 e 5): "))
print(f"O computador escolheu o número {numero_sorteado}.")
if palpite == numero_sorteado:
    print("Parabéns! Você ACERTOU em cheio!")
else:
    print("Que pena! Você ERROU. Tente novamente na próxima rodada!")