import random
numero_secreto = random.randint(1, 10)
acertou = False
print("=== JOGO DA ADIVINHAÇÃO ===")
print("O computador escolheu um número entre 1 e 10. Consegues adivinhar?")
for tentativa in range(1, 5):
    palpite = int(input(f"Tentativa {tentativa} de 4. Qual é o teu palpite? "))
    if palpite == numero_secreto:
        print(f"Parabéns! Acertaste no número secreto {numero_secreto} na tentativa {tentativa}!")
        acertou = True
        break
    else:
        if palpite < numero_secreto:
            print("O número secreto é MAIOR do que o teu palpite.")
        else:
            print("O número secreto é MENOR do que o teu palpite.")
if not acertou:
    print(f"Esgotaste as tuas 4 tentativas! O número secreto era o {numero_secreto}. Fim do jogo!")